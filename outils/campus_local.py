"""Démonstration locale. Ne demande ni mot de passe ni accès à Cisco."""
import argparse
import json
import sys
import threading
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

BASE = Path(__file__).resolve().parent
ATLAS = BASE.parent
LOCAL = "127.0.0.1"
AUTH = "/dna/system/api/v1/auth/token"
API = "/dna/intent/api/v1/"
LISTE = API + "network-device"
SOURCES = {LISTE: "network_device", API + "network-health": "network_health",
           API + "client-health": "client_health", API + "issues": "issues"}


def donnees(nom):
    return json.loads((ATLAS / "planb" / f"dnac_{nom}.json").read_text(encoding="utf-8"))


class Campus(BaseHTTPRequestHandler):
    """Ce serveur local illustre le passage du jeton. Il ne vérifie aucun compte."""
    def log_message(self, *args):
        pass  # ne pas journaliser les données de requête

    def repondre(self, code, objet):
        contenu = json.dumps(objet, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("X-Source", "Atelier-LOCAL-PlanB")
        self.send_header("Content-Length", str(len(contenu)))
        self.end_headers()
        self.wfile.write(contenu)

    def do_POST(self):
        if self.path != AUTH:
            return self.repondre(404, {"erreur": "Chemin absent du labo local."})
        if self.headers.get("Authorization"):
            return self.repondre(400, {"erreur": "Labo local sans identifiants. Choisir No Auth."})
        self.repondre(200, donnees("token"))

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path not in SOURCES:
            return self.repondre(404, {"erreur": "Chemin absent du labo local."})
        if self.headers.get("X-Auth-Token") != donnees("token")["Token"]:
            return self.repondre(401, {"erreur": "Jeton absent ou incorrect (simulation locale)."})
        resultat = donnees(SOURCES[url.path])
        nom = parse_qs(url.query).get("hostname", [""])[0]
        if nom and url.path == LISTE:
            resultat["response"] = [d for d in resultat["response"] if d["hostname"] == nom]
        self.repondre(200, resultat)


def demo(serveur):
    """Les quatre requêtes du niveau 0, exécutées contre le serveur de cet ordinateur."""
    def demander(methode, chemin, jeton=None):
        entetes = {"Accept": "application/json"}
        if jeton:
            entetes["X-Auth-Token"] = jeton
        client = HTTPConnection(*serveur.server_address, timeout=5)
        try:
            client.request(methode, chemin, headers=entetes)
            retour = client.getresponse()
            print(f"{methode} {chemin}  ->  HTTP {retour.status}")
            return json.loads(retour.read())
        finally:
            client.close()

    print("ATELIER LOCAL | Réponses du dossier planb | Aucun contact avec Cisco")
    print("Ce test ne valide ni ton compte ni ton accès à la sandbox.\n")
    print("1. Obtenir un jeton fictif, sans mot de passe.")
    jeton = demander("POST", AUTH)["Token"]
    print("\n2. Lire la liste avec le jeton dans X-Auth-Token.")
    equipements = demander("GET", LISTE, jeton)["response"]
    for ligne in equipements:
        print(f"   {ligne['hostname']:<18} {ligne['managementIpAddress']:<16} {ligne['reachabilityStatus']}")
    pannes = [d for d in equipements if d["reachabilityStatus"] == "Unreachable"]
    print(f"   {len(equipements)} équipements, {len(pannes)} injoignable(s) pour le contrôleur.")
    print("\n3. Refaire exactement le même GET sans le jeton.")
    print("  ", demander("GET", LISTE)["erreur"])
    print("   Le serveur a répondu. Il refuse de donner la liste.")
    if pannes:
        print("\n4. Filtrer avec le jeton et le nom de l'équipement à examiner.")
        filtre = urlencode({"hostname": pannes[0]["hostname"]})
        fiche = demander("GET", LISTE + "?" + filtre, jeton)["response"][0]
        print("   ", {k: fiche[k] for k in ("hostname", "managementIpAddress", "reachabilityStatus")})
    print("\nÀ expliquer : pourquoi le GET réussit-il alors qu'un switch est injoignable ?")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=["demo", "postman"], default="demo", nargs="?")
    args = parser.parse_args()
    manuel = args.action == "postman"
    try:
        with ThreadingHTTPServer((LOCAL, 8765 if manuel else 0), Campus) as serveur:
            if manuel:
                print("Labo local sur http://127.0.0.1:8765. Arrêt avec Ctrl+C.")
                print("Dans Postman Desktop, importe outils/01_LOCAL.json.")
                print("Aucun identifiant. Essaie les requêtes 1, 2, 7, 3. Aucune preuve DevNet.")
                serveur.serve_forever()
            else:
                t = threading.Thread(target=serveur.serve_forever, daemon=True)
                t.start()
                try:
                    demo(serveur)
                finally:
                    serveur.shutdown()
                    t.join()
    except KeyboardInterrupt:
        print("\nAtelier arrêté.")
    except OSError as exc:
        raise SystemExit(f"Atelier local indisponible ({exc}). Ferme le double éventuel ou lis les JSON de planb.")


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        raise SystemExit("Utilise Python 3.10 ou plus.")
    main()
