# Atlas Distribution · NetOps Cisco

**Assia Belaissia · E59 · GSR2 · ENSA de Tanger**  
Virtualisation des réseaux · Décembre 2026

Le campus, le routeur de site et le datacenter sont les trois périmètres du projet. Le [carnet de réponses](REPONSES.md) relie les observations aux requêtes et aux données utilisées.

J’ai exécuté les six niveaux en plan B sur mon poste. Le cas le plus parlant est celui du commutateur **atlas-acc-02**. L’inventaire le signale comme injoignable et l’incident P1 reprend son adresse. La supervision permet donc de passer d’une liste à une priorité d’intervention.

[39 pièces de preuve classées](captures/README.md) · [Conformité à l’énoncé](CONFORMITE.md) · [Guide de la vidéo](captures/N5/demonstration.md)

**Périmètre des résultats.** Sur ACI, le tenant `Atlas-E59` a été déployé et relu sur la sandbox réelle le 27/12/2026 : [déploiement HTTP 200](captures/N4/03-reel-deploiement.png), [relecture des cinq objets](captures/N4/04-reel-verification.png), [liste des tenants](captures/N4/05-reel-liste.png) et [arbre du tenant](captures/N4/06-reel-arbre.png). Le 29/12/2026, le cycle réel complet a suivi : [suppression puis recréation](captures/N4/07-reel-suppression-recreation.png), [tenant recréé dans l’APIC](captures/N4/08-reel-tenant-recree.png) et [nettoyage final](captures/N4/09-reel-nettoyage.png). Catalyst Center et IOS XE ont renvoyé des erreurs ; leurs résultats sont en plan B. Les 16 tests automatisés réussissent en local.

## Vérification rapide sur un poste déjà équipé

Sous PowerShell, depuis le dossier du projet, lancer la commande suivante.

```powershell
.\venv\Scripts\python.exe .\outils\verifier_local.py
```

Cette commande impose le plan B dans une copie temporaire, sans copier le fichier `.env`. Elle exécute les 16 tests, produit l’inventaire et les deux rapports, puis rejoue le déploiement et le nettoyage. Le dossier local `resultats_locaux/` contient les trois sorties de la dernière exécution. Il est exclu de Git. La commande ne touche ni à la sandbox ni à l’état de travail du simulateur.

### Vérifier le refus HTTP et l’idempotence sur un seul écran

Dans PowerShell, lancer `.\venv\Scripts\python.exe .\outils\preuve_locale.py`. Ce [contrôle complémentaire](outils/preuve_locale.py) présente le message du programme face à une réponse HTTP 401 simulée, puis compte les écritures dans une copie temporaire de l’état. Lors de mon [contrôle du 27 décembre](captures/N5/05-cycle-local.webp), le premier déploiement a effectué deux écritures locales et le second aucune. Le nettoyage a supprimé les deux objets. La lecture finale a confirmé leur absence. Ce test hors ligne ne prouve ni un rejet de mot de passe sur Cisco ni un déploiement réel.

## Installation

Python 3.10 ou plus. Depuis la racine du dépôt, sur un nouveau poste Windows avec PowerShell, exécuter une seule fois les commandes suivantes.

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.exemple .env }
```

Sous Linux ou macOS, utiliser `python3 -m venv venv`, `source venv/bin/activate`, puis `python -m pip install -r requirements.txt`. Copier `.env.exemple` vers `.env` seulement si ce dernier n’existe pas encore.

## Configuration

Le modèle démarre en lecture locale avec `ETUDIANT=E59`, `PLAN_B=1`, `VERIFIER_TLS=1` et `ECRITURES` vide. Le plan B lit les réponses enregistrées dans [planb/](planb/). Il ne valide ni les identifiants Cisco ni la disponibilité d’un équipement.

En mode DevNet (`PLAN_B=0`), renseigner uniquement dans `.env` les adresses HTTPS `DNAC_URL` et `APIC_URL`, le nom d’hôte `XE_HOST` sans protocole et les identifiants des sessions actives. Garder `VERIFIER_TLS=1` par défaut. Le kit prévoit `VERIFIER_TLS=0` pour les seules sandboxes à certificat autosigné. Vérifier que `git check-ignore .env` renvoie `.env`. Ne jamais publier les mots de passe, cookies ou jetons de session.

## Parcours et résultats

| Niveau | Action | Résultat et preuve |
|---|---|---|
| 0 · Postman | Envoyer les requêtes 1, 2, 7 puis 3 | [Huit captures](captures/N0/) du 26 décembre. Cinq équipements, dont un injoignable. |
| 1 · Inventaire | `python inventaire.py` | [CSV d’inventaire](captures/N1/inventaire.csv) issu des données du plan B et [contrôle des erreurs](captures/N1/controle-local.md). |
| 2 · Supervision | `python sante.py` | [Rapport de santé](captures/N2/rapport_sante.md) issu des données du plan B : score 75, 57 clients, trois incidents actifs. [Essai au seuil 100](captures/N2/seuil-100.md). |
| 3 · IOS XE | `python routeur.py lire` | [Trois lectures HTTP 404](captures/N3/) sur DevNet. [Cycle de la Loopback](captures/N3/essai-local.md) testé localement. |
| 4 · ACI | `python datacenter.py lister` | Réel : [déploiement HTTP 200](captures/N4/03-reel-deploiement.png), [relecture des cinq objets](captures/N4/04-reel-verification.png), [liste des tenants](captures/N4/05-reel-liste.png) et [arbre du tenant](captures/N4/06-reel-arbre.png). Cycle réel du 29/12 : [suppression puis recréation](captures/N4/07-reel-suppression-recreation.png), [tenant recréé dans l’APIC](captures/N4/08-reel-tenant-recree.png) et [nettoyage final](captures/N4/09-reel-nettoyage.png). |
| 5 · Orchestration | `python atlas.py -h` | [Deux déploiements et nettoyage simulés](captures/N5/essai-local.md) · [Vidéo de démonstration](https://drive.google.com/file/d/1IAhFQ7x6ZLNalQ25KxFEOBVZb2yH5GpD/view?usp=sharing). |

- N0 · [Réservation](captures/N0/07-reservation.webp) · [POST 401](captures/N0/08-refus.webp) · [Inventaire local](captures/N0/03-inventaire.webp) · [401 volontaire](captures/N0/04-sans-jeton.webp)
- N1 · [Terminal](captures/N1/01-inventaire.webp) · [CSV dans Excel](captures/N1/02-excel.webp)
- N2 · [Seuil 80](captures/N2/01-seuil80.webp) · [Seuil 100](captures/N2/02-seuil100.webp)
- N3 · [Port 830](captures/N3/04-port830.webp) · [Avant et création](captures/N3/05-creation.webp) · [Après et suppression](captures/N3/06-netconf.webp) · [État final](captures/N3/07-apres.webp)
- N4 · [Déploiement simulé](captures/N4/01-tenant.webp) · [Recréation simulée](captures/N4/02-recreation.webp)
- N5 · [Relance et nettoyage](captures/N5/01-relance.webp) · [Tests](captures/N5/02-tests.webp) · [Git](captures/N5/03-git.webp)

### Rejouer les requêtes Postman en local

Pour reproduire le scénario sans compte Cisco, lancer `python outils/campus_local.py postman` et importer [01_LOCAL.json](outils/01_LOCAL.json) dans Postman Desktop. Conserver `http://127.0.0.1:8765` et **No Auth** pour la demande du jeton fictif. Exécuter 1, 2, 7 puis 3. Arrêter le serveur avec Ctrl+C. La commande `python outils/campus_local.py demo` rejoue aussi ces quatre échanges dans le terminal.

### Inventaire du campus

`python inventaire.py` affiche les cinq colonnes demandées et écrit `inventaire.csv` dans le dossier du projet. Le fichier est régénérable et exclu de Git. Un échec d’authentification arrête la lecture avant l’export. Un CSV existant peut alors dater d’une exécution précédente.

### Supervision

`python sante.py` crée `rapport_sante.md` au seuil de 80. Pour reproduire le deuxième essai, exécuter `python sante.py --seuil 100` et ouvrir `rapport_sante_100.md`. La date de génération figure en haut du rapport. En plan B, les mesures elles-mêmes proviennent du jeu de données enregistré. Les sorties de travail sont ignorées par Git. Le dossier des preuves conserve une transcription du deuxième essai.

### Routeur IOS XE

Avec `PLAN_B=1`, exécuter `python routeur.py` pour afficher les interfaces, créer la Loopback locale, la relire et afficher son XML. Pour contrôler chaque étape, passer une action à la fois à `python routeur.py` dans l’ordre `lire`, `creer`, `creer`, `verifier`, `netconf`, `lire`, `supprimer`. La seconde création du niveau 3 sert à observer un remplacement.

Les écritures réelles nécessitent une réservation autorisée, des lectures valides, la vérification des serveurs et l’activation explicite de `ECRITURES=E59` dans le fichier privé. La lecture NETCONF exige une clé d’hôte déjà vérifiée. L’interface de gestion est exclue des écritures. Une occupation inattendue du nom ou de l’adresse bloque la modification. En simulation, les changements vont dans `.etat_planb_E59.json`, jamais dans les réponses d’origine.

### Datacenter ACI

En local, `python datacenter.py` liste les tenants, applique le modèle complet et le relit. Les actions disponibles sont `lister`, `deployer`, `verifier` et `supprimer`. Le test de recréation enchaîne suppression, déploiement et vérification avant le nettoyage final. Le script contrôle le nom et la description du tenant, les cinq objets principaux et les relations du modèle.

Après les refus TLS décrits dans le journal, le déploiement a réussi sur la sandbox avec la vérification du certificat désactivée, comme le prévoit le kit. Ce réglage ne garantit pas l’identité du serveur et ne convient pas à la production. Preuves : [déploiement HTTP 200](captures/N4/03-reel-deploiement.png), [relecture des cinq objets](captures/N4/04-reel-verification.png), [liste des tenants](captures/N4/05-reel-liste.png) et [arbre du tenant](captures/N4/06-reel-arbre.png).

### Outil unique et tests

Les commandes `python atlas.py inventaire` et `python atlas.py sante` reprennent les niveaux 1 et 2. Pour le cycle des deux objets, exécuter `python atlas.py etat`, puis `python atlas.py deployer` deux fois, contrôler avec `python atlas.py etat`, lancer `python atlas.py nettoyer` et terminer par `python atlas.py etat`. Si une lecture échoue, l’état reste inconnu. Contrôler toute modification partielle avant de poursuivre.

En plan B, `python -m unittest -b -v` lance la suite complète de 16 tests hors ligne. La capture [transcription expurgée des 16 tests](captures/N5/06-pytest-final.md) documente cette vérification finale. Une exécution antérieure, conservée dans [04-pytest.webp](captures/N5/04-pytest.webp), montre 10 tests et 3 sous-tests réussis en 0,89 s avec pytest 9.2.0 sous Python 3.13.14. Les scénarios d’erreur sont simulés : ils ne valident pas une connexion à un équipement Cisco.

Pour lancer la suite complète dans le venv activé, avec `PLAN_B=1` et `ETUDIANT=E59`, exécuter `python -m pip install pytest` puis `python -m pytest -v` depuis la racine du projet.

La démonstration finale demandée par le cours dure cinq minutes sur les sandboxes réelles. Voir le [déroulé et les preuves à réunir](captures/N5/demonstration.md).

## Journal des indisponibilités

Les heures correspondent à l’horloge du poste de travail au Maroc. Les essais du 27 décembre concernent les services DevNet. Les captures locales du 26 décembre documentent l’entraînement avec les données fournies.

| Date et heure | Service et action | Observation | Décision |
|---|---|---|---|
| 27/12/2026 · 15 h 04 à 16 h 25 | Catalyst Center Always On, quatre lancements | Réservation `Active` mais `Authentication failed` dans I/O. L’écran de connexion affiche `Login Failed`. | L’activation de la réservation ne garantit pas l’accès au contrôleur. |
| 27/12/2026 · même séance | Catalyst Center, `POST /dna/system/api/v1/auth/token` dans Postman | `401 Unauthorized`. Aucun jeton Cisco obtenu. | Poursuivre l’inventaire et la supervision sur les réponses du plan B. |
| 27/12/2026 · 17 h 35 à 17 h 40 | Catalyst 8000v Always On, GET du nom, des interfaces puis de `/restconf` sur HTTPS 443 | `404 Not Found`, corps HTML pour les trois lectures. | Aucune configuration reçue. Utiliser les fichiers RESTCONF fournis. |
| 27/12/2026 · 17 h 43 à 17 h 45 | Tests TCP et ouverture SSH | Port 830, `TcpTestSucceeded : False`. Port 22, `TcpTestSucceeded : True`. SSH présente la clé d’hôte. | NETCONF inaccessible depuis ce poste pendant le test. L’invite SSH ne démontre pas une connexion authentifiée. |
| 27/12/2026 · 20 h 42 | Catalyst Center Always On, [nouvelle réservation](captures/N1/03-catalyst-2042.webp) | `Authentication failed` dans I/O → Quick Access. | Même message que dans l’après-midi. Le portail signale un échec sans en préciser la cause. |
| 27/12/2026 · 20 h 45 | Catalyst Center, [inventaire.py en mode DEVNET](captures/N1/04-inventaire-tls.webp) | `Certificat TLS non validé. Vérifie le nom et le certificat du labo.` | Arrêt avant l’authentification HTTP. Aucun inventaire distant récupéré. Le 401 Postman correspond à un autre essai. |

Le 27/12/2026, la [réservation ACI Simulator Always On](captures/N4/00-reservation.webp) apparaît active avec le statut `OK` dans I/O. Cette étape confirme le lancement du laboratoire. J’ai ensuite ouvert System → Dashboard. Edge affichait « Not secure ». Lors du contrôle suivant, Python a refusé le certificat. La consultation du tableau de bord ne confirme ni l’accès API ni la création du tenant.

**27/12/2026 · ACI Simulator, contrôle HTTPS depuis mon poste.** J’ai lancé un GET sans identifiants sur `https://sandboxapicdc.cisco.com/` avec Python Requests. Extrait du terminal, sans le chemin utilisateur :

```text
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate (_ssl.c:1032)
```

La négociation TLS a échoué avant toute réponse HTTP. Cette vérification concernait la racine du site. Elle ne teste pas le mot de passe, les droits d’écriture ou la disponibilité de l’API après authentification. J’ai conservé la vérification TLS et distingué les opérations locales des observations dans le navigateur.

**27/12/2026 · ACI Simulator, connexion via Postman.** La [requête POST vers `/api/aaaLogin.json`](captures/N4/00d-postman-tls.webp) s’est arrêtée avec le message `SSL Error: Self signed certificate`, vérification SSL activée. Aucun statut HTTP reçu. Je n’ai donc pas pu valider la connexion par API depuis ce poste. À ce moment, le déploiement et la recréation étaient illustrés par le plan B. La consultation du tableau de bord reste une observation réelle distincte.

Ces observations ne suffisent pas à identifier la cause du refus ni à conclure à une panne générale. Le bandeau qui cite Secure Firewall Management Center concerne un autre service.

**27/12/2026 · vers 22 h 25 · ACI, déploiement réussi.** Avec `VERIFIER_TLS=0`, réglage prévu par le kit pour la sandbox, le POST a renvoyé HTTP 200 et les cinq objets ont été relus. Le tenant est [visible dans l’APIC](captures/N4/05-reel-liste.png).

## Objets réservés à E59 et nettoyage

Seuls `Loopback159` (`10.100.59.1/32`) et le tenant `Atlas-E59` sont prévus. Après chaque écriture, relire l’état. En fin de séance, retirer uniquement les objets personnels et vérifier leur absence.

| Séance | Périmètre | Résultat |
|---|---|---|
| 27/12/2026 | Catalyst Center et IOS XE, essais DevNet | Aucune création observée. Aucune suppression envoyée. |
| 27/12/2026 | ACI, sandbox réelle | Tenant `Atlas-E59` [déployé](captures/N4/03-reel-deploiement.png) et [relu](captures/N4/04-reel-verification.png). Je l’ai ensuite supprimé, sans capture à cette séance. |
| 29/12/2026 | ACI, sandbox réelle | [suppression puis recréation](captures/N4/07-reel-suppression-recreation.png), [tenant recréé dans l’APIC](captures/N4/08-reel-tenant-recree.png) et [nettoyage final](captures/N4/09-reel-nettoyage.png). Aucun objet E59 ne reste après la relecture. |
| 27/12/2026 | Simulation E59, copie de test | Après nettoyage, la Loopback et le tenant sont absents. Un second nettoyage ne provoque aucune erreur. |
| 27/12/2026 | Mon poste, plan B | Après la relance, les deux objets sont conformes. Après nettoyage, le routeur et le datacenter indiquent chacun « absent ». |

## Sources et méthode

J’ai exécuté les six niveaux en plan B sur mon ordinateur avec les données du kit étudiant. J’ai conservé mes captures et distingué les résultats locaux de mes essais sur Cisco.
