"""Contrôle complémentaire E59, isolé du réseau et de l'état de travail."""
import io
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import requests

# Ces réglages ne s'appliquent qu'au processus de ce script.
os.environ.update(PLAN_B="1", ETUDIANT="E59", VERIFIER_TLS="1", ECRITURES="")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import appui
import atlas
import inventaire


def refus_local():
    """Passer un objet Response 401 à la fonction de connexion réelle."""
    refus = requests.Response()
    refus.status_code = 401
    with patch.object(inventaire, "PLAN_B", False), patch.object(appui, "PLAN_B", False), \
            patch.object(inventaire, "url", return_value="https://exemple.invalid"), \
            patch.object(inventaire, "param", return_value=""), \
            patch("requests.request", return_value=refus) as appel:
        try:
            inventaire.jeton()
        except SystemExit as erreur:
            if appel.call_count != 1 or "HTTP 401" not in str(erreur):
                raise
            print("N1 | Réponse simulée |", erreur)
            return
        raise SystemExit("Échec du contrôle du refus HTTP.")


def cycle():
    for action in ("etat", "deployer", "deployer", "etat", "nettoyer", "etat"):
        avant = appui.etat_local()
        with redirect_stdout(io.StringIO()), patch.object(
            appui, "simuler", wraps=appui.simuler
        ) as ecritures:
            # Les deux modules importent simuler directement.
            with patch.object(atlas.routeur, "simuler", ecritures), \
                    patch.object(atlas.dc, "simuler", ecritures):
                getattr(atlas, action)()
        apres = appui.etat_local()
        routeur, tenant = atlas.routeur.etat(), atlas.etat_aci()
        print(f"N5 | {action:9} | Loopback159 {routeur:8} | Atlas-E59 {tenant:8}"
              f" | écritures locales : {ecritures.call_count}")
        attendu = "conforme" if action == "deployer" or (action == "etat" and avant) else "absent"
        if (routeur, tenant) != (attendu, attendu):
            raise SystemExit("État inattendu.")
        if action == "deployer" and avant and (avant != apres or ecritures.call_count):
            raise SystemExit("La relance a modifié les objets.")
    if appui.etat_local():
        raise SystemExit("Nettoyage incomplet.")


if __name__ == "__main__":
    print("E59 | PLAN B | Simulation hors ligne | Aucun appel Cisco")
    with TemporaryDirectory() as dossier, \
            patch.object(appui, "MEMOIRE", Path(dossier) / "etat.json"), \
            patch("requests.sessions.Session.request", side_effect=SystemExit("Réseau interdit")):
        refus_local()
        cycle()
    print("Contrôles réussis | Relance sans écriture | Nettoyage vérifié")
