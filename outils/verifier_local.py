"""Exécuter les contrôles du projet E59 dans une copie temporaire sans .env."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

RACINE = Path(__file__).resolve().parent.parent
MODULES = ("appui", "commun", "inventaire", "sante", "routeur", "datacenter",
           "atlas", "test_atlas", "test_inventaire")
SORTIES = ("inventaire.csv", "rapport_sante.md", "rapport_sante_100.md")


def main():
    # Les variables du processus priment sur tout réglage du poste.
    env = dict(os.environ, ETUDIANT="E59", PLAN_B="1", VERIFIER_TLS="1",
               ECRITURES="", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    with tempfile.TemporaryDirectory(prefix="atlas-e59-") as tmp:
        dossier = Path(tmp)
        for module in MODULES:
            shutil.copyfile(RACINE / (module + ".py"), dossier / (module + ".py"))
        shutil.copytree(RACINE / "planb", dossier / "planb")

        def lancer(*args):
            print("\n> python", *args, flush=True)
            etape = subprocess.run([sys.executable, *args], env=env, cwd=dossier)
            if etape.returncode:
                raise SystemExit("Contrôle interrompu. Voir le message précédent.")

        print("PLAN B E59 | Données locales uniquement | Aucun accès à Cisco")
        lancer("-m", "unittest", "-b", "-v", "test_inventaire", "test_atlas")
        lancer("atlas.py", "inventaire")
        lancer("atlas.py", "sante")
        lancer("sante.py", "--seuil", "100")
        for action in ("etat", "deployer", "deployer", "etat", "nettoyer", "etat"):
            lancer("atlas.py", action)

        etat = (dossier / ".etat_planb_E59.json").read_text(encoding="utf-8")
        if json.loads(etat) != {}:
            raise SystemExit("Des objets locaux subsistent après le nettoyage.")
        destination = RACINE / "resultats_locaux"
        destination.mkdir(exist_ok=True)
        for nom in SORTIES:
            shutil.copyfile(dossier / nom, destination / nom)
        print("\nE59 | Test local réussi | Aucun objet simulé restant dans la copie")
        print("CSV et rapports dans", destination)


if __name__ == "__main__":
    main()
