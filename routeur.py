"""Niveau 3. Les modifications sont limitées à la Loopback E59 du TP."""
import argparse
from xml.dom import minidom
from xml.parsers.expat import ExpatError
from xml.etree import ElementTree as ET
import requests
from appui import autoriser, etat_local, lancer, requete, simuler
from commun import DELAI, ETUDIANT, PLAN_B, numero_etudiant, param, planb

CHEMIN = "ietf-interfaces:interfaces"
MASQUE = "255.255.255.255"
TYPE = "iana-if-type:softwareLoopback"
DESCRIPTION = f"Projet Atlas - etudiant {ETUDIANT}"


def nom_loopback():
    return f"Loopback{100 + numero_etudiant()}"


def adresse_loopback():
    return f"10.100.{numero_etudiant()}.1"


def modele():
    return {"name": nom_loopback(), "description": DESCRIPTION,
            "type": TYPE, "enabled": True,
            "ietf-ip:ipv4": {"address": [{"ip": adresse_loopback(), "netmask": MASQUE}]}}


def cible():
    return CHEMIN + "/interface=" + nom_loopback()


def rest(methode, chemin, **options):
    if methode != "GET":
        autoriser()
        if chemin != cible() or methode not in {"PUT", "DELETE"}:
            raise SystemExit("Cible refusée.")
    hote = param("XE_HOST")
    if any(c in hote for c in "/@:#? ") or "\\" in hote:
        raise SystemExit("XE_HOST attend un nom d’hôte seul, sans https:// ni port.")
    port = int(param("XE_RESTCONF_PORT", "443"))
    adresse = f"https://{hote}:{port}/restconf/data/{chemin}"
    fmt = "application/yang-data+json"
    return requete(requests, methode, adresse, auth=(param("XE_USER"), param("XE_PASSWORD")),
                   headers={"Accept": fmt, "Content-Type": fmt}, **options)


def interfaces():
    if PLAN_B:
        # Le fichier d'origine reste intact. E07 est un exemple distinct.
        lignes = planb("restconf_interfaces.json")[CHEMIN]["interface"]
        locale = etat_local().get("loopback")
        if locale:
            lignes.append(locale)
    else:
        lignes = rest("GET", CHEMIN).json()[CHEMIN]["interface"]
    if not isinstance(lignes, list):
        raise SystemExit("Liste des interfaces illisible.")
    return lignes


def adresses(i):
    return (i.get("ietf-ip:ipv4") or {}).get("address", [])


def lire():
    cle = "Cisco-IOS-XE-native:hostname"
    if PLAN_B:
        nom = planb("restconf_hostname.json")[cle]
    else:
        nom = rest("GET", "Cisco-IOS-XE-native:native/hostname").json()[cle]
    print("Routeur :", nom)
    print("Nom | Adresse / masque | Active (administratif) | Description")
    for i in interfaces():
        ips = ", ".join(a["ip"] + "/" + str(a.get("netmask", a.get("prefix-length", "?")))
                        for a in adresses(i))
        print(i["name"], ips or "—", i.get("enabled", "?"), i.get("description", ""),
              sep=" | ")


def etat():
    """Trois états distincts. Une lecture en erreur reste une erreur."""
    tous = interfaces()
    candidats = [i for i in tous if i["name"] == nom_loopback()]
    if any(a.get("ip") == adresse_loopback() for i in tous if i["name"] != nom_loopback()
           for a in adresses(i)):
        return "conflit"
    if not candidats:
        return "absent"
    if len(candidats) != 1:
        return "conflit"
    i = candidats[0]
    ips = adresses(i)
    if len(ips) != 1:
        return "conflit"
    a = ips[0]
    bon_masque = a.get("netmask") == MASQUE or str(a.get("prefix-length")) == "32"
    if (a["ip"] == adresse_loopback() and bon_masque and i.get("description") == DESCRIPTION
            and i.get("type") == TYPE and i.get("enabled", True) is True):
        return "conforme"
    return "conflit"


def verifier():
    statut = etat()
    if statut != "conforme":
        raise SystemExit(f"{nom_loopback()} : {statut}. Vérification interrompue.")
    print("Relue :", nom_loopback(), adresse_loopback(), MASQUE, DESCRIPTION)


def creer():
    autoriser()
    avant = etat()
    if avant == "conflit":
        raise SystemExit("Nom ou IP en conflit. Aucune écriture.")
    if PLAN_B:
        simuler("loopback", modele())
        print("PUT simulé", "201 (création)" if avant == "absent" else "204 (remplacement)")
    else:
        # Au niveau 3, la seconde exécution envoie à nouveau le même modèle.
        r = rest("PUT", cible(), json={"ietf-interfaces:interface": modele()})
        print("PUT HTTP", r.status_code)
    verifier()


def supprimer():
    autoriser()
    avant = etat()
    if avant == "conflit":
        raise SystemExit("Objet non conforme. Suppression bloquée.")
    if avant == "absent":
        print(nom_loopback(), "déjà absente")
        return
    if PLAN_B:
        simuler("loopback", None)
    else:
        print("DELETE HTTP", rest("DELETE", cible()).status_code)
    if etat() != "absent":
        raise SystemExit("Suppression non confirmée.")
    print(nom_loopback(), "absente après relecture")


def netconf():
    if PLAN_B:
        if etat() != "conforme":
            raise SystemExit("Crée d’abord la Loopback simulée.")
        print("Exemple XML E07 adapté à E59, sans session SSH.")
        xml = planb("netconf_loopback.xml").replace("Loopback107", nom_loopback())
        xml = xml.replace("10.100.7.1", adresse_loopback()).replace("E07", ETUDIANT)
    else:
        try:
            from ncclient import manager
        except ImportError:
            raise SystemExit("Le module ncclient est requis en mode connecté.")
        filtre = ('<interfaces xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">'
                  f'<interface><name>{nom_loopback()}</name></interface></interfaces>')
        try:
            with manager.connect(host=param("XE_HOST"), port=int(param("XE_NETCONF_PORT", "830")),
                                 username=param("XE_USER"), password=param("XE_PASSWORD"),
                                 device_params={"name": "iosxe"}, timeout=DELAI,
                                 hostkey_verify=True, look_for_keys=False, allow_agent=False) as m:
                xml = m.get_config(source="running", filter=("subtree", filtre)).data_xml
        except Exception as exc:
            raise SystemExit(f"NETCONF ({type(exc).__name__}) : vérifie la clé d'hôte, le compte et le port.")
    verifier_xml(xml)


def verifier_xml(xml):
    """Contrôler le même objet dans les deux modèles et limiter la sortie à son interface."""
    espaces = {"if": "urn:ietf:params:xml:ns:yang:ietf-interfaces",
               "ip": "urn:ietf:params:xml:ns:yang:ietf-ip"}
    try:
        racine = ET.fromstring(xml)
        document = minidom.parseString(xml)
    except (ET.ParseError, ExpatError):
        raise SystemExit("NETCONF : réponse XML illisible.")
    interfaces_xml = racine.findall(".//if:interface", espaces)
    if len(interfaces_xml) != 1:
        raise SystemExit("NETCONF : une seule interface filtrée était attendue.")
    interface = interfaces_xml[0]
    if (interface.findtext("if:name", namespaces=espaces) != nom_loopback()
            or interface.findtext("if:description", namespaces=espaces) != DESCRIPTION):
        raise SystemExit("NETCONF : nom ou description inattendu.")
    adrs = interface.findall("ip:ipv4/ip:address", espaces)
    if (len(adrs) != 1 or adrs[0].findtext("ip:ip", namespaces=espaces) != adresse_loopback()
            or not (adrs[0].findtext("ip:netmask", namespaces=espaces) == MASQUE
                    or adrs[0].findtext("ip:prefix-length", namespaces=espaces) == "32")):
        raise SystemExit("NETCONF : l’adresse IPv4 ou le masque ne concorde pas.")
    noeud = document.getElementsByTagNameNS(espaces["if"], "interface")[0]
    # Conserver les déclarations xmlns héritées pour un extrait XML autonome.
    parent = noeud.parentNode
    while parent and parent.nodeType == parent.ELEMENT_NODE:
        for cle, valeur in parent.attributes.items():
            if (cle == "xmlns" or cle.startswith("xmlns:")) and not noeud.hasAttribute(cle):
                noeud.setAttribute(cle, valeur)
        parent = parent.parentNode
    print("\n".join(ligne for ligne in noeud.toprettyxml(indent="  ").splitlines() if ligne.strip()))


def main():
    actions = {"lire": lire, "creer": creer, "verifier": verifier, "netconf": netconf, "supprimer": supprimer}
    p = argparse.ArgumentParser(description="Sans action : lire, créer, vérifier et lire par NETCONF.")
    p.add_argument("action", choices=actions, nargs="?")
    choix = p.parse_args().action
    if choix:
        actions[choix]()
    else:
        lire()
        creer()  # la relecture est déjà incluse
        netconf()


if __name__ == "__main__":
    lancer(main)
