"""Aides du guide. Le module commun.py du professeur reste inchangé."""
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

import requests
from commun import DELAI, DOSSIER, ETUDIANT, PLAN_B, VERIFIER_TLS, executer, param

MODE = "SIMULATION LOCALE" if PLAN_B else "DEVNET"
MEMOIRE = DOSSIER / ".etat_planb_E59.json"


def verifier_code():
    if ETUDIANT != "E59" or os.getenv("PLAN_B") not in {"0", "1"}:
        raise SystemExit("Vérifie atlas/.env : ETUDIANT=E59 et PLAN_B=1 ou 0.")


def autoriser():
    verifier_code()
    if not PLAN_B and os.getenv("ECRITURES") != "E59":
        raise SystemExit("Écriture bloquée. Vérifie le labo, tes droits et ECRITURES.")


def url(nom):
    valeur = param(nom).rstrip("/")
    parsed = urlsplit(valeur)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
            or parsed.query or parsed.fragment):
        raise SystemExit(f"Vérifie {nom} : adresse HTTPS de la sandbox sans identifiants.")
    return valeur


def etat_local():
    if not PLAN_B:
        raise SystemExit("État local réservé au plan B.")
    if not MEMOIRE.is_file():
        return {}
    return json.loads(MEMOIRE.read_text(encoding="utf-8"))


def simuler(nom, valeur):
    """État sauvegardé entre deux lancements. Jamais d'écriture dans planb/."""
    donnees = etat_local()
    if valeur is None:
        donnees.pop(nom, None)
    else:
        donnees[nom] = valeur
    temporaire = MEMOIRE.with_suffix(".tmp")
    temporaire.write_text(json.dumps(donnees, indent=2), encoding="utf-8")
    temporaire.replace(MEMOIRE)


def requete(client, methode, adresse, **options):
    """Pas de redirection d'identifiants, de jetons ou de corps de réponse affiché."""
    verifier_code()
    if PLAN_B:
        raise SystemExit("Aucun appel distant en plan B.")
    if not VERIFIER_TLS:
        raise SystemExit("Cette aide attend VERIFIER_TLS=1 et un certificat de confiance.")
    if not adresse.startswith("https://"):
        raise SystemExit("HTTPS attendu.")
    try:
        r = client.request(methode, adresse, verify=True, timeout=DELAI,
                           allow_redirects=False, **options)
        if 300 <= r.status_code < 400:
            raise SystemExit("Redirection HTTP : vérifie l’adresse de l’API.")
        r.raise_for_status()
    except requests.HTTPError as exc:
        statut = exc.response.status_code
        detail = {401: "identifiants refusés ou jeton expiré",
                  403: "action non autorisée", 404: "ressource ou chemin introuvable"}
        raise SystemExit(f"HTTP {statut} : {detail.get(statut, 'requête refusée')} ({methode})")
    except requests.exceptions.SSLError:
        raise SystemExit("Certificat TLS non validé. Vérifie le nom et le certificat du labo.")
    return r


def lancer(fonction):
    verifier_code()
    print(f"[{MODE}] {ETUDIANT}")
    try:
        executer(fonction)
    except (KeyError, ValueError, TypeError, AttributeError, IndexError) as exc:
        raise SystemExit(f"Format ou valeur inattendue ({type(exc).__name__}). Compare le JSON dans Postman.")
    except requests.RequestException as exc:
        raise SystemExit(f"Appel impossible ({type(exc).__name__}). Vérifie la session.")
    except OSError as exc:
        raise SystemExit(f"Lecture ou écriture impossible ({type(exc).__name__}). Vérifie les fichiers.")
