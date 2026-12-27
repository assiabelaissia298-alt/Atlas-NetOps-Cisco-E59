"""Niveau 2. Une seule authentification pour tout le rapport."""
import argparse
from datetime import datetime
from commun import DOSSIER
from appui import MODE, lancer
from inventaire import jeton, lire, equipements

SEUIL = 80
BASE = "/dna/intent/api/v1/"


def rapport(appareils, reseau, clients, incidents, seuil):
    alertes = []
    dernier = max(reseau, key=lambda x: int(x.get("timeinMillis") or 0), default={})
    score = dernier.get("healthScore")
    if score is None or float(score) < 0:
        score = "indisponible"
    elif float(score) < seuil:
        alertes.append(f"Santé du réseau à {score}, sous le seuil de {seuil}")
    absents = [a.get("hostname", "?") for a in appareils
               if a.get("reachabilityStatus") == "Unreachable"]
    if absents:
        alertes.append("Injoignables : " + ", ".join(absents))

    ouverts = [i for i in incidents if str(i.get("status")).lower() == "active"]
    ouverts.sort(key=lambda i: i.get("priority") or "P9")
    urgents = [i for i in ouverts if i.get("priority") in ("P1", "P2")]
    if urgents:
        alertes.append(f"{len(urgents)} incident(s) actif(s) P1 ou P2")

    date = datetime.now().astimezone().strftime("%d/%m/%Y %H:%M %z")
    lignes = [f"# État du campus Atlas • {date}", "", f"{MODE} • seuil {seuil}",
              "", "## Alertes", ""]
    for alerte in alertes or ["Aucune alerte sur les mesures disponibles"]:
        lignes.append("- " + alerte)
    lignes += ["", "## Équipements", "", f"Score du réseau : {score}",
               "\nBons / moyens / mauvais : " + " / ".join(
                  str(dernier.get(c, "?")) for c in ("goodCount", "fairCount", "badCount"))]
    lignes.append("")
    for a in appareils:
        lignes.append(f"- {a.get('hostname', '?')} • {a.get('reachabilityStatus', '?')}")
    if not appareils:
        lignes.append("Inventaire vide.")
    lignes += ["", "## Clients", ""]
    if not clients:
        lignes.append("Mesures indisponibles.")
    for site in clients:
        details = {d["scoreCategory"]["value"]: d for d in site.get("scoreDetail", [])}
        lignes.append(f"Site {site.get('siteId', '?')}\n")
        for cle, nom in (("ALL", "Total"), ("WIRED", "Filaires"), ("WIRELESS", "Wi-Fi")):
            d = details.get(cle, {})
            note = d.get("scoreValue")
            valeur = f"{d.get('clientCount', '?')} clients, score {note}"
            if str(note) == "-1":
                valeur = "aucun client"
            elif note is None:
                valeur = "mesure indisponible"
            lignes.append(f"- {nom} : {valeur}")
    lignes += ["", "## Incidents ouverts", ""]
    for i in ouverts:
        lignes.append(f"- {i.get('priority', '?')} • {i.get('name', '?')}")
    if not ouverts:
        lignes.append("Aucun incident actif dans la réponse.")
    return "\n".join(lignes) + "\n"


def main(seuil=SEUIL):
    t = jeton()
    texte = rapport(equipements(t),
                    lire(BASE+"network-health", t, "dnac_network_health.json"),
                    lire(BASE+"client-health", t, "dnac_client_health.json"),
                    lire(BASE+"issues", t, "dnac_issues.json"), seuil)
    nom = "rapport_sante.md" if seuil == SEUIL else f"rapport_sante_{seuil}.md"
    (DOSSIER / nom).write_text(texte, encoding="utf-8")
    print(texte, end="")
    print("Fichier :", nom)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Rapport du campus")
    p.add_argument("--seuil", type=int, default=SEUIL)
    args = p.parse_args()
    if not 0 <= args.seuil <= 100:
        p.error("le seuil doit être compris entre 0 et 100")
    lancer(lambda: main(args.seuil))
