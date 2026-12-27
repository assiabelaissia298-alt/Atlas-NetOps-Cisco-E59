"""Niveau 5. Orchestration avec contrôle de l'état avant et après chaque action."""
import argparse
import requests
import inventaire
import sante
import routeur
import datacenter as dc
from appui import autoriser, lancer


ERREURS = (SystemExit, OSError, KeyError, TypeError, ValueError, IndexError,
           AttributeError, requests.RequestException)


def etat():
    # Une lecture impossible sur une API ne masque pas l'autre résultat.
    echec = False
    for nom, fonction in (("Routeur", routeur.etat), ("Datacenter", etat_aci)):
        try:
            print(nom, ":", fonction())
        except ERREURS as exc:
            echec = True
            print(nom, ": état inconnu", exc if isinstance(exc, SystemExit) else type(exc).__name__)
    if echec:
        raise SystemExit("Contrôle partiel. Vérifie les accès avant toute modification.")


def etat_aci():
    with dc.connexion() as s:
        return dc.etat(s)


def deployer():
    autoriser()
    print("Déploiement d’" + dc.TENANT)
    with dc.connexion() as s:
        r, d = routeur.etat(), dc.etat(s)
        if any(x not in ("absent", "conforme") for x in (r, d)):
            raise SystemExit("Conflit. Contrôle tes objets avant de poursuivre.")
        print("1/3 Routeur :", end=" ")
        if r == "absent":
            routeur.creer()
            print(routeur.nom_loopback(), "créée")
        else:
            print(routeur.nom_loopback(), "déjà là")
        print("2/3 Datacenter :", end=" ")
        if d == "absent":
            dc.deployer(s)
            print(dc.TENANT, "créé")
        else:
            print(dc.TENANT, "déjà là")
        print("3/3 Vérification :")
        routeur.verifier()
        dc.verifier(s)
        print("Déploiement terminé : les deux objets sont conformes.")


def nettoyer():
    autoriser()
    # Essayer les deux nettoyages, même si l’un des accès est interrompu.
    erreurs = []
    for nom, action in (("Routeur", routeur.supprimer), ("Datacenter", nettoyer_aci)):
        try:
            action()
        except ERREURS as exc:
            erreurs.append(nom + " : " + (str(exc) if isinstance(exc, SystemExit) else type(exc).__name__))
    if erreurs:
        raise SystemExit("Nettoyage incomplet. " + " / ".join(erreurs))


def nettoyer_aci():
    with dc.connexion() as s:
        dc.supprimer(s)


def main():
    fonctions = {"inventaire": (inventaire.main, "Afficher les appareils et exporter le CSV"),
                 "sante": (sante.main, "Générer le rapport de santé"),
                 "etat": (etat, "Lire les deux états sans modifier les objets"),
                 "deployer": (deployer, "Créer les objets manquants et relire les deux"),
                 "nettoyer": (nettoyer, "Supprimer les objets personnels et contrôler leur absence")}
    p = argparse.ArgumentParser(description="Atlas Distribution • E59")
    subs = p.add_subparsers(dest="commande", required=True)
    for nom, (_, aide) in fonctions.items():
        subs.add_parser(nom, help=aide)
    commande = p.parse_args().commande
    lancer(fonctions[commande][0])


if __name__ == "__main__":
    main()
