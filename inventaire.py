"""Niveau 1. Les requêtes Postman 1 et 2 deviennent deux appels Python."""
import csv
import requests
from commun import DOSSIER, PLAN_B, param, planb
from appui import lancer, requete, url

CHAMPS = ("hostname", "managementIpAddress", "platformId",
          "softwareVersion", "reachabilityStatus")
TITRES = ("Nom", "Adresse IP", "Modèle", "Version", "État")


def jeton():
    # Aucune valeur du jeton ne doit apparaître dans le terminal.
    if PLAN_B:
        reponse = planb("dnac_token.json")
    else:
        adresse = url("DNAC_URL") + "/dna/system/api/v1/auth/token"
        r = requete(requests, "POST", adresse,
                    auth=(param("DNAC_USER"), param("DNAC_PASSWORD")))
        reponse = r.json()
    token = reponse.get("Token")
    if not isinstance(token, str) or not token.strip():
        raise SystemExit("Jeton absent de la réponse. Vérifie l’authentification.")
    return token


def lire(chemin, token, fichier_planb):
    """Expose la même liste en mode connecté et avec les réponses enregistrées."""
    if PLAN_B:
        donnees = planb(fichier_planb)
    else:
        entetes = {"X-Auth-Token": token, "Accept": "application/json"}
        r = requete(requests, "GET", url("DNAC_URL") + chemin, headers=entetes)
        donnees = r.json()
    lignes = donnees["response"]
    if not isinstance(lignes, list):
        raise SystemExit("La clé response ne contient pas une liste. Vérifie le JSON.")
    return lignes


def equipements(token):
    return lire("/dna/intent/api/v1/network-device", token, "dnac_network_device.json")


def cellule(valeur):
    # Garde les textes commençant comme des formules sous forme de texte dans Excel.
    s = str(valeur if valeur is not None else "—")
    return "'" + s if s.lstrip().startswith(("=", "+", "-", "@")) else s


def main():
    appareils = equipements(jeton())
    lignes = [TITRES]
    for appareil in appareils:
        lignes.append([cellule(appareil.get(champ)) for champ in CHAMPS])
    largeurs = [max(len(x) for x in colonne) for colonne in zip(*lignes)]
    for ligne in lignes:
        print("  ".join(v.ljust(t) for v, t in zip(ligne, largeurs)))
    with (DOSSIER / "inventaire.csv").open("w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, delimiter=";").writerows(lignes)
    print(len(appareils), "équipement(s) reçus • inventaire.csv")


if __name__ == "__main__":
    lancer(main)
