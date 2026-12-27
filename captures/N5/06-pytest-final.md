# Suite finale des tests · transcription expurgée

**Exécution documentée :** 27/12/2026 · Windows · Python 3.13.14 · pytest 9.2.0  
**Résultat visible sur la capture source :** 16 tests réussis, 3 sous-tests réussis, en 0,36 s.

Le chemin personnel Windows affiché sur la ligne `rootdir` a volontairement été omis de cette transcription. La capture source n'est pas conservée dans cette branche, car un simple calque de masquage laisserait le texte original récupérable.

## Résumé des tests

| Test | Résultat |
|---|---|
| `test_conflit` | PASSED |
| `test_inventaire` | PASSED |
| `test_mesures_desordonnees` | PASSED |
| `test_modele_aci` | PASSED |
| `test_netconf_et_relecture` | PASSED |
| `test_nettoyage_partiel_puis_reprise` | PASSED |
| `test_objets_et_relance` | PASSED |
| `test_protection_interface_de_gestion` | PASSED |
| `test_repetition_sans_ecriture` | PASSED |
| `test_reprise_apres_creation_du_routeur` | PASSED |
| `test_sans_client` | PASSED |
| `test_seuil_et_incidents` | PASSED |
| `test_un_post_aci_et_sans_du_contrat` | PASSED |
| `test_erreurs` | PASSED (3 sous-tests : HTTP 401, absence de réponse, sandbox injoignable) |
| `test_export` | PASSED |
| `test_refus_sans_ecraser_le_csv` | PASSED |

```text
16 passed, 3 subtests passed in 0.36s
```

**Portée :** cette exécution valide les tests automatisés sur le mode plan B. Elle ne constitue pas une validation de connexion ni de déploiement sur un équipement Cisco réel.
