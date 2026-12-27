"""Contrôles locaux du CSV et des erreurs HTTP, sans connexion à DevNet."""
import csv
import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import requests
import appui
import inventaire as inv


class TestInventaire(unittest.TestCase):
    def test_export(self):
        with tempfile.TemporaryDirectory() as dossier, \
                patch.object(inv, "DOSSIER", Path(dossier)), patch.object(inv, "PLAN_B", True), \
                patch("requests.request", side_effect=AssertionError("Accès réseau inattendu")), \
                redirect_stdout(io.StringIO()) as ecran:
            inv.main()
            with (Path(dossier) / "inventaire.csv").open(encoding="utf-8-sig", newline="") as f:
                lignes = list(csv.reader(f, delimiter=";"))
            self.assertEqual(lignes[0], list(inv.TITRES))
            self.assertEqual(len(lignes), 6)
            self.assertTrue(all(len(ligne) == 5 for ligne in lignes))
            self.assertEqual([l[0] for l in lignes if l[-1] == "Unreachable"], ["atlas-acc-02"])
            self.assertNotIn(inv.jeton(), ecran.getvalue())

    def test_erreurs(self):
        refus = requests.Response()
        refus.status_code = 401
        cas = [(refus, "HTTP 401"), (requests.Timeout(), "Pas de réponse"),
               (requests.ConnectionError(), "Sandbox injoignable")]
        for effet, message in cas:
            with self.subTest(message=message), patch.object(inv, "PLAN_B", False), \
                    patch.object(appui, "PLAN_B", False), patch.object(appui, "VERIFIER_TLS", True), \
                    patch.object(appui, "verifier_code"), patch.object(inv, "param", return_value=""), \
                    patch.object(inv, "url", return_value="https://test.invalid"), \
                    patch("requests.request", side_effect=[effet]) as envoyer:
                with self.assertRaisesRegex(SystemExit, message):
                    appui.executer(inv.jeton)
                self.assertEqual(envoyer.call_count, 1)
                self.assertTrue(envoyer.call_args.kwargs["verify"])
                self.assertEqual(envoyer.call_args.kwargs["timeout"], appui.DELAI)


if __name__ == "__main__":
    unittest.main()
