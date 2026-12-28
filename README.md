# Atlas Distribution — NetOps Cisco

**Assia Belaissia · E59 · GSR2 · ENSA de Tanger**  
Projet d’ingénierie réseau · Décembre 2026

## Présentation

Ce projet met en œuvre une chaîne de gestion et d’automatisation réseau organisée en six niveaux, du diagnostic par API à l’orchestration de ressources Cisco. Le périmètre couvre le campus, le routeur de site et le datacenter.

Le scénario commun s’appuie sur cinq équipements. L’inventaire identifie notamment le commutateur **atlas-acc-02** (`10.10.20.82`) comme injoignable. La supervision rapproche cet état d’un incident prioritaire afin de faciliter l’analyse et la priorisation d’une intervention.

Le [carnet de réponses](REPONSES.md) détaille les choix techniques et les observations. La [conformité à l’énoncé](CONFORMITE.md) met en correspondance les exigences et les preuves. L’[index des captures](captures/README.md) répertorie les éléments visuels.

## Architecture et parcours

| Niveau | Objectif | Technologies et livrables | Résultat vérifié |
|---|---|---|---|
| **N0 — Postman** | Interroger les API et analyser les réponses HTTP | Postman, Catalyst Center, variables d’environnement, jeton d’accès | Échanges locaux documentés ; demande réelle de jeton Catalyst Center refusée en HTTP 401. |
| **N1 — Inventaire** | Recenser les équipements et exporter leurs attributs | Python, Requests, JSON, CSV, fichier `.env` | Inventaire de cinq équipements à partir des données du plan B ; export CSV et gestion des erreurs testés localement. |
| **N2 — Supervision** | Consolider l’état du réseau, des clients et des incidents | Python, données Catalyst Center, seuils d’alerte, rapport Markdown | Score réseau de 75/100, 57 clients et trois incidents actifs dans le jeu de données fourni. |
| **N3 — IOS XE** | Lire et gérer une interface de routeur | RESTCONF, NETCONF, YANG, IOS XE, SSH | Lectures DevNet en HTTP 404 et port NETCONF 830 inaccessible pendant les essais ; cycle de configuration vérifié en plan B. |
| **N4 — ACI/APIC** | Déployer et relire une politique de datacenter | Cisco ACI, APIC, API REST, tenant, VRF, BD, EPG et contrat | Déploiement réel du tenant `Atlas-E59` avec réponse HTTP 200 et relecture des cinq objets ; suppression réalisée, sans capture dédiée. |
| **N5 — Orchestration** | Coordonner les opérations et contrôler leur répétition | Python, CLI, contrôles d’état, idempotence, tests automatisés | Cycle complet de déploiement, relance et nettoyage vérifié en plan B. |

### Architecture logique

- **Campus :** Catalyst Center fournit les données d’inventaire, de santé, de clients et d’incidents. Les niveaux N0 à N2 exploitent ces ressources.
- **Routeur de site :** le niveau N3 cible l’interface personnelle `Loopback159`, associée à `10.100.59.1/32`.
- **Datacenter :** le niveau N4 déploie le tenant ACI `Atlas-E59` et ses cinq objets principaux : VRF, bridge domain, deux EPG et contrat.
- **Orchestration :** le niveau N5 vérifie l’état des deux ressources, crée uniquement les éléments absents, relit le résultat et nettoie les objets du projet.

## Résultats et limites des essais

Les résultats réels et les simulations sont volontairement distingués.

### Catalyst Center

Les essais sur la sandbox DevNet n’ont pas permis d’obtenir un jeton : Catalyst Center a renvoyé **HTTP 401 Unauthorized** et l’interface de réservation a affiché « Authentication failed ». Un essai ultérieur du script d’inventaire s’est arrêté lors de la validation TLS. Aucun inventaire distant n’a donc été récupéré pendant ces séances. Les niveaux N1 et N2 ont été vérifiés avec les fichiers de données fournis dans `planb/`.

### IOS XE

Les trois lectures effectuées sur Catalyst 8000v ont renvoyé **HTTP 404 Not Found** avec un corps HTML. Le port NETCONF **830** n’était pas joignable depuis le poste au moment du contrôle. Le port SSH 22 répondait, mais l’invite de vérification de clé d’hôte ne constitue pas une session SSH authentifiée. Aucune configuration réelle de Loopback n’est revendiquée. Le cycle RESTCONF/NETCONF présenté dans les preuves correspond au plan B.

### Cisco ACI / APIC

Après les premiers refus de validation du certificat autosigné, j’ai utilisé le réglage `VERIFIER_TLS=0` prévu par le kit pour cette sandbox. Le déploiement du tenant `Atlas-E59` a alors reçu **HTTP 200**. La relecture a confirmé les cinq objets attendus ; la liste des tenants et l’arbre du tenant sont également documentés. J’ai ensuite supprimé le tenant. La suppression réelle n’a pas de capture dédiée. La recréation et les cycles répétés présentés dans les autres preuves sont des simulations locales, et non des opérations APIC réelles.

La désactivation de la vérification TLS ne confirme pas l’identité du serveur. Elle est limitée à cet environnement de laboratoire et ne doit pas être reprise en production.

### Orchestration et tests

Le plan B permet de rejouer les scénarios sans envoyer de requêtes aux équipements Cisco. Le contrôle local documente deux écritures au premier déploiement, aucune écriture lors de la relance, puis le nettoyage des deux objets. Les tests automatisés couvrent notamment les conflits, les erreurs HTTP, l’idempotence, la protection de l’interface de gestion et le nettoyage partiel.

La transcription [des tests du 27 décembre](captures/N5/06-pytest-final.md) rapporte 16 tests et 3 sous-tests réussis. Le workflow GitHub Actions exécute pour sa part `python -m unittest discover -b -v` sous Python 3.12. Ces deux modes d’exécution sont distincts. Le résultat d’une exécution locale ne doit pas être interprété comme un résultat CI ; l’état du workflow est à vérifier dans l’onglet Actions du dépôt.

## Installation

Prérequis : **Python 3.10 ou plus**.

Sous Windows, depuis la racine du dépôt :

```powershell
python -m venv venv
.\\venv\\Scripts\\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.exemple .env }
```

Sous Linux ou macOS :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.exemple .env
```

Le fichier `.env` est privé et exclu de Git. Ne publiez aucun mot de passe, jeton, cookie ou identifiant de session.

## Configuration et modes d’exécution

Le modèle `.env.exemple` privilégie le plan B : `ETUDIANT=E59`, `PLAN_B=1`, `VERIFIER_TLS=1` et `ECRITURES` vide. Les données de référence sont conservées dans [planb/](planb/). Ce mode ne valide ni les identifiants Cisco ni la disponibilité d’un équipement.

Pour un essai DevNet, renseigner les paramètres d’accès dans le fichier local `.env` : `DNAC_URL`, `APIC_URL`, `XE_HOST` et les identifiants associés. Conserver `VERIFIER_TLS=1) par défaut. La valeur `VERIFIER_TLS=0` n’est prévue que pour les sandboxes à certificat autosigné. Les écritures doivent rester désactivées tant que l’accès, l’état initial et l’autorisation de modification ne sont pas confirmés.

## Commandes utiles

| Besoin | Commande |
|---|---|
| Afficher l’aide de l’outil | `python atlas.py --help` |
| Générer l’inventaire | `python inventaire.py` ou `python atlas.py inventaire` |
| Générer le rapport de santé | `python sante.py` ou `python atlas.py sante` |
| Lire l’état des deux ressources | `python atlas.py etat` |
| Déployer les ressources manquantes | `python atlas.py deployer` |
| Nettoyer les ressources du projet | `python atlas.py nettoyer` |
| Lancer les tests hors ligne | `python -m unittest discover -b -v` |
| Exécuter le contrôle local complet | `python outils/verifier_local.py` |
| Vérifier le refus HTTP et l’idempotence | `python outils/preuve_locale.py` |

Le contrôle local complet travaille dans un répertoire temporaire, impose le plan B et ne copie pas le fichier `.env`. Il ne modifie ni la sandbox ni l’état de travail du simulateur principal.

## Captures et documentation

- [Captures N0 — Postman](captures/N0/)
- [Captures N1 — Inventaire](captures/N1/)
- [Captures N2 — Supervision](captures/N2/)
- [Captures N3 — IOS XE](captures/N3/)
- [Captures N4 — ACI/APIC](captures/N4/)
- [Captures N5 — Orchestration et tests](captures/N5/)
- [Carnet de réponses](REPONSES.md)
- [Matrice de conformité](CONFORMITE.md)
- [Déroulé de la démonstration](captures/N5/demonstration.md)

La vidéo de démonstration de cinq minutes sur les sandboxes reste à réaliser. Si les accès ne sont pas disponibles, toute présentation en plan B doit être annoncée comme une simulation et faire l’objet de l’accord de l’enseignant.

## Transparence

J’ai réalisé les manipulations décrites dans les journaux et les preuves disponibles. Les opérations non accessibles sur les sandboxes ont été vérifiées à l’aide du plan B, sans présenter ces simulations comme des exécutions réelles. ChatGPT et Codex m’ont assistée pour le développement des scripts, la préparation des tests et la structuration de la documentation.
