"""Tests du plan B exécutables par unittest ou pytest."""
import copy
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import appui
import atlas
import datacenter as dc
import routeur as rt
import inventaire
import sante
from commun import planb


class TestsAtlas(unittest.TestCase):
    def setUp(self):
        if not all(m.PLAN_B for m in (appui, inventaire, rt, dc)):
            self.fail("Les tests nécessitent PLAN_B=1. Aucun accès distant.")
        appui.verifier_code()
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        memo = patch.object(appui, "MEMOIRE", Path(tmp.name) / "test.json")
        memo.start()
        self.addCleanup(memo.stop)
        reseau = patch("requests.sessions.Session.request", side_effect=AssertionError("Réseau interdit en test"))
        reseau.start()
        self.addCleanup(reseau.stop)

    def test_inventaire(self):
        liste = inventaire.equipements(inventaire.jeton())
        self.assertEqual(len(liste), 5)
        self.assertEqual([d["hostname"] for d in liste if d["reachabilityStatus"] == "Unreachable"],
                         ["atlas-acc-02"])

    def test_seuil_et_incidents(self):
        def donnees(nom):
            return planb("dnac_" + nom + ".json")["response"]
        contexte = [donnees(n) for n in ("network_device", "network_health", "client_health", "issues")]
        self.assertNotIn("sous le seuil", sante.rapport(*contexte, 75))
        texte = sante.rapport(*contexte, 80)
        self.assertIn("sous le seuil de 80", texte)
        self.assertIn("2 incident(s)", texte)
        self.assertNotIn("Authentication failure", texte)
        self.assertLess(texte.index("- P1"), texte.index("- P3"))

    def test_sans_client(self):
        c = [{"scoreDetail": [{"scoreCategory": {"value": "WIRED"}, "scoreValue": -1}]}]
        self.assertIn("Filaires : aucun client", sante.rapport([], [], c, [], 80))

    def test_objets_et_relance(self):
        self.assertEqual(rt.nom_loopback(), "Loopback159")
        self.assertEqual(rt.adresse_loopback(), "10.100.59.1")
        atlas.deployer()
        premiere = appui.etat_local()
        atlas.deployer()
        self.assertEqual(appui.etat_local(), premiere)
        self.assertEqual(rt.etat(), "conforme")
        self.assertEqual(atlas.etat_aci(), "conforme")
        atlas.nettoyer()
        atlas.nettoyer()
        self.assertEqual(appui.etat_local(), {})

    def test_modele_aci(self):
        modele = dc.modele_tenant()
        # L'ordre des enfants dans une réponse de l'APIC peut changer.
        copie = copy.deepcopy(modele)
        copie["fvTenant"]["children"].reverse()
        self.assertTrue(dc.contient_modele(copie, modele))
        with dc.connexion() as s:
            dc.deployer(s)
            self.assertEqual(dc.lister_tenants(s).count("Atlas-E59"), 1)
            self.assertEqual(set(dc.objets(s)), dc.ATTENDUS)
            # Une politique modifiée garde les mêmes noms mais n'est plus conforme.
            enfants = copie["fvTenant"]["children"]
            filtre = next(c["vzFilter"] for c in enfants if "vzFilter" in c)
            entree = filtre["children"][0]["vzEntry"]["attributes"]
            self.assertEqual((entree["prot"], entree["dFromPort"], entree["dToPort"]),
                             ("tcp", "5432", "5432"))
            entree["dToPort"] = "5433"
            appui.simuler("tenant", copie)
            self.assertNotEqual(dc.etat(s), "conforme")
            with self.assertRaises(SystemExit):
                dc.supprimer(s)
            with self.assertRaises(SystemExit):
                atlas.deployer()
            self.assertEqual(rt.etat(), "absent")

    def test_netconf_et_relecture(self):
        with self.assertRaises(SystemExit):
            rt.netconf()
        rt.creer()
        rt.netconf()
        xml = planb("netconf_loopback.xml").replace("E07", "E59").replace("Loopback107", "Loopback159")
        with self.assertRaises(SystemExit):
            rt.verifier_xml(xml)  # L'exemple E07 a encore son adresse d'origine.
        rt.supprimer()
        self.assertEqual(rt.etat(), "absent")

    def test_repetition_sans_ecriture(self):
        atlas.deployer()
        with patch.object(rt, "creer") as creer, patch.object(dc, "deployer") as deployer:
            atlas.deployer()
            creer.assert_not_called()
            deployer.assert_not_called()
        atlas.nettoyer()
        self.assertEqual(appui.etat_local(), {})

    def test_conflit(self):
        objet = rt.modele()
        objet["description"] = "Autre séance"
        appui.simuler("loopback", objet)
        with self.assertRaises(SystemExit):
            rt.supprimer()
        self.assertEqual(appui.etat_local()["loopback"], objet)


if __name__ == "__main__":
    unittest.main()
