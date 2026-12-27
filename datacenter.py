"""Niveau 4. Reproduction du modèle de la requête 3 du dossier APIC."""
import argparse
import requests
from appui import autoriser, etat_local, lancer, requete, simuler, url
from commun import ETUDIANT, PLAN_B, numero_etudiant, param, planb

TENANT = "Atlas-" + ETUDIANT
DESCRIPTION = "Projet NetOps, etudiant " + ETUDIANT
CHEMIN = "/api/mo/uni/tn-" + TENANT + ".json"
ATTENDUS = {("fvCtx", "vrf-prod"), ("fvBD", "bd-boutique"),
            ("vzBrCP", "web-vers-db"), ("fvAEPg", "web"), ("fvAEPg", "db")}


def objet(classe, attributs, *enfants):
    contenu = {"attributes": attributs}
    if enfants:
        contenu["children"] = list(enfants)
    return {classe: contenu}


def modele_tenant():
    vrf = objet("fvCtx", {"name": "vrf-prod"})
    bd = objet("fvBD", {"name": "bd-boutique"},
               objet("fvRsCtx", {"tnFvCtxName": "vrf-prod"}),
               objet("fvSubnet", {"ip": f"10.{100 + numero_etudiant()}.1.1/24"}))
    filtre = objet("vzFilter", {"name": "postgresql"},
                   objet("vzEntry", {"name": "tcp-5432", "etherT": "ip", "prot": "tcp",
                                     "dFromPort": "5432", "dToPort": "5432"}))
    lien = objet("vzRsSubjFiltAtt", {"tnVzFilterName": "postgresql"})
    contrat = objet("vzBrCP", {"name": "web-vers-db"}, objet("vzSubj", {"name": "sql"}, lien))
    web = objet("fvAEPg", {"name": "web"},
                objet("fvRsBd", {"tnFvBDName": "bd-boutique"}),
                objet("fvRsCons", {"tnVzBrCPName": "web-vers-db"}))
    db = objet("fvAEPg", {"name": "db"},
               objet("fvRsBd", {"tnFvBDName": "bd-boutique"}),
               objet("fvRsProv", {"tnVzBrCPName": "web-vers-db"}))
    application = objet("fvAp", {"name": "boutique"}, web, db)
    return objet("fvTenant", {"name": TENANT, "descr": DESCRIPTION},
                 vrf, bd, filtre, contrat, application)


def api(s, methode, chemin, **options):
    r = requete(s, methode, url("APIC_URL") + chemin, **options)
    donnees = r.json() if r.content else {"imdata": []}
    items = donnees["imdata"]
    if not isinstance(items, list):
        raise SystemExit("Réponse APIC illisible, opération interrompue.")
    if methode == "GET" and int(donnees.get("totalCount", len(items))) > len(items):
        raise SystemExit("Réponse APIC paginée. Impossible de conclure sur une page partielle.")
    if any("error" in item for item in items):
        raise SystemExit("L’APIC a renvoyé une erreur. Vérifie la session et le modèle.")
    if methode == "GET" and not r.content:
        raise SystemExit("Réponse vide de l’APIC. État inconnu.")
    if methode in ("POST", "DELETE") and chemin != "/api/aaaLogin.json":
        print(methode, "HTTP", r.status_code)
    return items


def connexion():
    s = requests.Session()
    if PLAN_B:
        planb("aci_login.json")  # lecture du modèle, pas de compte réel
    else:
        login = objet("aaaUser", {"name": param("APIC_USER"), "pwd": param("APIC_PASSWORD")})
        api(s, "POST", "/api/aaaLogin.json", json=login)
        if "APIC-cookie" not in s.cookies:
            raise SystemExit("Cookie APIC absent. Vérifie la session.")
    return s


def tenants(s):
    if PLAN_B:
        lignes = planb("aci_tenants.json")["imdata"]
        modele = etat_local().get("tenant")
        if modele:
            lignes.append(modele)
    else:
        lignes = api(s, "GET", "/api/class/fvTenant.json")
    return [t["fvTenant"]["attributes"] for t in lignes]


def lister_tenants(s):
    return [t["name"] for t in tenants(s)]


def lister(s):
    noms = lister_tenants(s)
    print(len(noms), "tenants :", ", ".join(noms))


def objets(s):
    if PLAN_B:
        # Extraire les classes du modèle réellement sauvegardé dans le simulateur.
        def parcourir(noeud):
            for classe, info in noeud.items():
                if classe in {"fvCtx", "fvBD", "fvAEPg", "vzBrCP"}:
                    yield (classe, info["attributes"]["name"])
                for enfant in info.get("children", []):
                    yield from parcourir(enfant)
        return list(parcourir(etat_local().get("tenant") or {}))
    items = api(s, "GET", CHEMIN, params={"query-target": "subtree",
                "target-subtree-class": "fvCtx,fvBD,fvAEPg,vzBrCP"})
    return [(classe, info["attributes"]["name"]) for item in items for classe, info in item.items()]


def contient_modele(observe, attendu):
    """Comparer les relations aussi, quel que soit l'ordre des enfants de l'APIC."""
    classe, definition = next(iter(attendu.items()))
    if classe not in observe:
        return False
    recu = observe[classe]
    valeurs = recu.get("attributes", {})
    if any(valeurs.get(k) != v for k, v in definition["attributes"].items()):
        return False
    enfants = recu.get("children", [])
    cibles = definition.get("children", [])
    # Les attributs par défaut peuvent varier. Un objet de projet supplémentaire
    # ou une relation différente demande en revanche une inspection manuelle.
    classes = {"fvCtx", "fvBD", "fvSubnet", "fvAp", "fvAEPg", "vzBrCP", "vzFilter",
               "vzEntry", "vzSubj", "fvRsCtx", "fvRsBd", "fvRsCons", "fvRsProv", "vzRsSubjFiltAtt"}
    utiles = [enfant for enfant in enfants if classes.intersection(enfant)]
    return len(utiles) == len(cibles) and all(
        sum(contient_modele(enfant, cible) for enfant in utiles) == 1 for cible in cibles
    )


def configuration_conforme(s):
    if PLAN_B:
        arbres = [etat_local().get("tenant", {})]
    else:
        arbres = api(s, "GET", CHEMIN, params={"rsp-subtree": "full"})
    return len(arbres) == 1 and contient_modele(arbres[0], modele_tenant())


def etat(s):
    trouves = [t for t in tenants(s) if t["name"] == TENANT]
    if not trouves:
        return "absent"
    if len(trouves) != 1 or trouves[0].get("descr") != DESCRIPTION:
        return "conflit"
    existants = objets(s)
    if len(existants) != 5 or set(existants) != ATTENDUS:
        return "incomplet ou différent"
    return "conforme" if configuration_conforme(s) else "incomplet ou différent"


def verifier(s):
    statut = etat(s)
    if statut != "conforme":
        raise SystemExit(f"{TENANT} : {statut}. Contrôle le contenu dans l’APIC.")
    relus = objets(s)
    if len(relus) != 5 or set(relus) != ATTENDUS:
        raise SystemExit("Le contenu a changé pendant la vérification.")
    for classe, nom in sorted(relus):
        print(classe, nom)
    print(TENANT, "• 5 objets attendus relus")


def deployer(s):
    autoriser()
    if etat(s) not in {"absent", "conforme"}:
        raise SystemExit("Tenant en conflit ou incomplet. Aucune modification.")
    modele = modele_tenant()
    if PLAN_B:
        simuler("tenant", modele)
        print("POST simulé")
    else:
        api(s, "POST", "/api/mo/uni.json", json=modele)
    verifier(s)


def supprimer(s):
    autoriser()
    avant = etat(s)
    if avant == "absent":
        print(TENANT, "déjà absent")
        return
    if avant != "conforme":
        raise SystemExit("Suppression bloquée. Inspecte le tenant avec le responsable du labo.")
    if PLAN_B:
        simuler("tenant", None)
    else:
        api(s, "DELETE", CHEMIN)
    if etat(s) != "absent":
        raise SystemExit("Suppression non confirmée.")
    print(TENANT, "absent après relecture")


def main():
    actions = {"lister": lister, "deployer": deployer, "verifier": verifier, "supprimer": supprimer}
    p = argparse.ArgumentParser(description="Sans action : lister, déployer et vérifier.")
    p.add_argument("action", choices=actions, nargs="?")
    choix = p.parse_args().action
    with connexion() as s:
        if choix:
            actions[choix](s)
        else:
            lister(s)
            deployer(s)  # vérification incluse


if __name__ == "__main__":
    lancer(main)
