# Atlas Distribution · Carnet de réponses

**Assia Belaissia · E59**  
Les [incidents sur les sandboxes](README.md#journal-des-indisponibilités) sont consignés à part. Les mesures du campus ci-dessous proviennent du plan B.

## Niveau 0 • Postman • Catalyst Center

[Réservation](captures/N0/07-reservation.webp) · [POST 401](captures/N0/08-refus.webp) · [Inventaire local](captures/N0/03-inventaire.webp) · [401 volontaire](captures/N0/04-sans-jeton.webp)

Le 26 décembre 2026, le simulateur local a servi à comparer quatre requêtes. Le 27 décembre, la demande de jeton sur DevNet a échoué avant la lecture de l’inventaire.

### 0.1 — Pourquoi POST pour le jeton ?

La [première requête](captures/N0/01-post.webp) demande au serveur d’émettre un jeton. L’API prévoit `POST /dna/system/api/v1/auth/token` pour cette opération. Un GET sert ici à consulter des ressources existantes. Sur DevNet, la demande utilise Basic Auth sur HTTPS. Le simulateur local accepte une requête sans identifiants et renvoie [un jeton fictif](captures/N0/02-jeton-masque.webp), masqué sur la capture.

### 0.2 — Où passe le jeton ?

Postman récupère le champ `Token` puis envoie sa valeur dans l’en-tête `X-Auth-Token` des requêtes suivantes. En cas d’expiration, il faut demander un nouveau jeton, mettre à jour la variable et relancer la lecture. La seule présence de l’en-tête ne garantit pas la validité du jeton.

### 0.3 — Combien d’équipements sont joignables ?

L’[inventaire affiché](captures/N0/03-inventaire.webp) contient cinq équipements. Quatre sont joignables. Le commutateur d’accès **atlas-acc-02** (`10.10.20.82`) est le seul dont `reachabilityStatus` vaut `Unreachable`. Le filtre par nom confirme cette observation dans le [jeu de données fourni](planb/dnac_network_device.json).

### 0.4 — Que signifie l’erreur volontaire ?

Le [GET sans jeton](captures/N0/04-sans-jeton.webp) renvoie **401 Unauthorized** et le message « Jeton absent ou incorrect (simulation locale). » Le serveur répond et refuse l’accès à la liste. Le 401 reçu sur DevNet intervient à une autre étape, dès la demande du jeton par POST. Ce sont deux essais distincts.

### 0.5 — Comment lire les codes HTTP ?

| Code | Interprétation | Exemple |
|---|---|---|
| 200 OK | La requête a abouti. | Lecture de l’inventaire. |
| 201 Created | Une nouvelle ressource a été créée. | Première création possible d’une interface. |
| 204 No Content | L’opération a réussi et la réponse ne contient pas de corps. | Suppression possible d’une interface. |
| 401 Unauthorized | L’authentification est absente ou refusée. | Lecture sans jeton. |
| 404 Not Found | Le serveur n’a pas trouvé la ressource demandée. | Réponse HTML reçue sur le chemin RESTCONF. |

Les exemples 201 et 204 illustrent le protocole. Aucune création réelle n’a été constatée lors de ces essais.

### 0.6 — Comment lire un équipement dans le JSON ?

`response` contient une liste. Chaque objet comporte notamment `hostname` pour le nom, `managementIpAddress` pour l’IP de gestion et `reachabilityStatus` pour l’état de joignabilité.

### Analyse d’un échange réussi

[Requête filtrée](captures/N0/05-filtre.webp) · [Résultat Postman](captures/N0/06-resultat.webp) · Simulation locale du 26 décembre

| Élément | Observation |
|---|---|
| Méthode | `GET`, lecture sans modification. |
| URL | `http://127.0.0.1:8765/dna/intent/api/v1/network-device?hostname=atlas-acc-02` |
| Paramètre | `hostname` sélectionne le commutateur recherché. |
| En-têtes | `Accept: application/json` et `X-Auth-Token: [masqué]`. |
| Corps de la requête | Vide. |
| Réponse | `200 OK` en 31 ms. La liste `response` contient un seul équipement. |

Extrait des champs utiles de la réponse locale, également présents dans le fichier fourni.

```json
{
  "response": [
    {
      "hostname": "atlas-acc-02",
      "managementIpAddress": "10.10.20.82",
      "role": "ACCESS",
      "reachabilityStatus": "Unreachable"
    }
  ]
}
```

Le code **200** décrit la réussite de la consultation. La valeur **Unreachable** décrit la difficulté du contrôleur à joindre le commutateur. Un inventaire peut donc être lu avec succès et signaler une panne.

## Niveau 1 • Inventaire Python

[Terminal](captures/N1/01-inventaire.webp) · [CSV dans Excel](captures/N1/02-excel.webp)

### 1.1 — Pourquoi définir un délai ?

Le délai de `commun.py` vaut 15 secondes. Avec Requests, il limite l’attente de connexion puis les périodes sans données pendant la lecture. Un échange peut durer plus de 15 secondes si des données arrivent régulièrement. Sans délai, un serveur silencieux pourrait bloquer tout l’inventaire.

### 1.2 — Quel est le rôle de raise_for_status() ?

Cette méthode lève une exception `HTTPError` pour une réponse 4xx ou 5xx. Le programme peut alors afficher un message adapté avant de chercher `Token` ou `response`. Ainsi, un corps vide après un 401 ne conduit pas à une erreur JSON qui masquerait la cause initiale.

### 1.3 — Pourquoi utiliser .env ?

L’adresse et le compte de la réservation changent indépendamment du code. Le fichier local `.env` permet de les adapter et reste exclu de Git. Sur le poste de travail, `git check-ignore .env` a renvoyé `.env` et `git ls-files -- .env` n’a renvoyé aucune ligne. La commande `git log --all -- .env` n’a affiché aucun commit dans mon historique local accessible. Le dépôt contient seulement le modèle `.env.exemple` avec les champs d’accès vides.

### 1.4 — Quel risque présente verify=False ?

Désactiver la vérification du certificat empêche de confirmer l’identité du serveur. Une connexion chiffrée pourrait alors aboutir chez un intermédiaire et lui transmettre le mot de passe ou le jeton. Le projet garde `VERIFIER_TLS=1` par défaut. La valeur 0 est réservée aux sandboxes à certificat autosigné, comme dans le kit.

### Contrôle de l’export

Le script écrit une ligne par équipement en conservant l’ordre de la réponse. Avec les données fournies, l’export contient cinq lignes de données et une ligne d’en-tête. Le séparateur est le point-virgule. Le [contrôle local](captures/N1/controle-local.md) précise aussi comment le traitement du 401 a été testé.

## Niveau 2 • Supervision

[Seuil 80](captures/N2/01-seuil80.webp) · [Seuil 100](captures/N2/02-seuil100.webp)

### 2.1 — Les trois réponses ont-elles la même structure ?

La clé `response` est commune, mais le contenu de chaque élément change.

| Ressource | Chemin dans la réponse | Observation dans le plan B |
|---|---|---|
| [Réseau](planb/dnac_network_health.json) | `response[i].healthScore` et les compteurs `goodCount`, `fairCount`, `badCount` | 75/100. Trois équipements en bonne santé, un moyen et un mauvais. |
| [Clients](planb/dnac_client_health.json) | `response[i].scoreDetail[j].scoreCategory.value`, puis `clientCount` et `scoreValue` au niveau du détail | 57 clients, dont 18 filaires et 39 sans fil. Scores respectifs des deux groupes de 100 et 79. |
| [Incidents](planb/dnac_issues.json) | `response[i].status`, `priority` et `name` | Quatre incidents enregistrés, dont trois actifs, de priorités P1, P2 et P3. |

La lecture des clients est la plus délicate. Il faut parcourir les détails du site, retrouver la catégorie par son nom et ne pas ajouter le total `ALL` aux sous-groupes. Un score de −1 indique qu’il n’y a aucun client dans la catégorie.

### 2.2 — Combien de requêtes nécessite le rapport ?

Sur DevNet, ce script effectue cinq appels pour un lancement réussi avec une seule page par ressource. Il demande un jeton par POST, puis lance quatre GET pour l’inventaire, le réseau, les clients et les incidents. Un processus qui reste actif pourrait conserver le jeton valide en mémoire, réutiliser la connexion HTTPS et lancer les lectures indépendantes en parallèle dans les limites de l’API. Il resterait alors quatre GET par cycle courant. En plan B, le script lit cinq fichiers et effectue **zéro appel réseau**.

### 2.3 — Quelle différence avec SNMP ?

SNMP permet de lire des compteurs précis sur chaque équipement, par exemple les erreurs d’un port. Catalyst Center fournit aussi une vue consolidée des appareils, des clients et des incidents. Ici, l’adresse `10.10.20.82` relie directement l’incident P1 au commutateur injoignable. Un compteur d’interface aiderait ensuite à chercher la cause.

### Test du seuil

Le score vaut 75. Le script signale donc une alerte aux seuils 80 et [100](captures/N2/seuil-100.md). Le contrôle complémentaire au seuil 75 ne déclenche aucune alerte de score, car la comparaison est strictement inférieure. Les alertes de joignabilité et de priorité restent indépendantes.

## Niveau 3 • Routeur IOS XE

[Port 830](captures/N3/04-port830.webp) · [Avant et création](captures/N3/05-creation.webp) · [Après et suppression](captures/N3/06-netconf.webp) · [État final](captures/N3/07-apres.webp)

### 3.1 — Que donnent deux créations successives ?

Les lectures DevNet du 27 décembre ont renvoyé du HTML avec `404 Not Found` sur [le nom](captures/N3/01-nom-404.webp), [les interfaces](captures/N3/02-interfaces-404.webp) et [la racine RESTCONF](captures/N3/03-restconf-404.webp). Aucun PUT réel n’a été tenté pendant ces essais.

Dans la [séquence locale](captures/N3/essai-local.md), le premier `creer` trouve la cible absente. Le simulateur représente la création par **201**, puis le remplacement de cette même interface par **204**. Ces valeurs sont programmées dans le simulateur. Un serveur réel peut aussi renvoyer 200 pour un remplacement. Après la seconde exécution, il reste une seule `Loopback159`, avec la même adresse. C’est l’effet sur l’état final qui démontre l’idempotence.

### 3.2 — Quand utiliser PUT, PATCH ou POST ?

- **PUT** vise une adresse connue, ici `ietf-interfaces:interfaces/interface=Loopback159`. Il crée la ressource absente ou remplace son contenu.
- **PATCH** décrit les modifications à apporter, par exemple une nouvelle description sans remplacer toutes les propriétés.
- **POST** peut demander à la ressource parente de créer un élément. Répéter la demande ne garantit pas à lui seul le même résultat.

### 3.3 — Les deux API reposent-elles sur le même modèle YANG ?

Dans les données du TP, oui. La structure de l’interface relève de `ietf-interfaces` et sa configuration IPv4 de `ietf-ip`. RESTCONF représente ici les données en JSON, NETCONF en XML. Dans les deux formats, la vérification porte sur `Loopback159`, sa description et `10.100.59.1` avec le masque `255.255.255.255`.

Le port 830 était inaccessible pendant l’essai. Le XML du plan B provient de [l’exemple E07](planb/netconf_loopback.xml), adapté à E59 en mémoire. Ce contrôle vérifie la cohérence des formats. Il ne démontre pas que le routeur réel a répondu.

### 3.4 — Que montre la CLI en SSH ?

Le poste a atteint le port 22 et affiché l’invite de vérification de clé d’hôte. Aucune session SSH authentifiée ni sortie CLI réelle n’a été recueillie. La commande à exécuter lors d’un accès authentifié est :

```text
show running-config interface Loopback159
```

**Exemple de sortie attendue, non observée sur le routeur :**

```text
interface Loopback159
 description Projet Atlas - etudiant E59
 ip address 10.100.59.1 255.255.255.255
```

Ces lignes décrivent la configuration prévue par le projet ; elles ne constituent pas une preuve de configuration réelle. La valeur et la description devront être relevées sur le routeur avant la suppression.

## Niveau 4 • Datacenter ACI

[Déploiement simulé](captures/N4/01-tenant.webp) · [Recréation simulée](captures/N4/02-recreation.webp)

### 4.1 — Quel est l’effet du deuxième déploiement ?

Dans l’[essai automatisé en plan B](captures/N4/essai-local.md), la liste passe de six à sept tenants au premier déploiement. Elle reste à sept au deuxième. Le tenant `Atlas-E59` conserve les mêmes cinq objets principaux. La répétition du modèle donne le même état final. Cette propriété permet de relancer l’automatisation sans créer un doublon. Le test de suppression puis recréation retrouve les mêmes objets. Le nettoyage ramène le total à six.

### 4.2 — Comment fonctionne le contrat ?

L’EPG **web** consomme le contrat `web-vers-db` via `fvRsCons`. L’EPG **db** le fournit via `fvRsProv`. Le sujet `sql` utilise le filtre `postgresql`, limité au protocole TCP et au port de destination 5432. Une connexion HTTP classique sur TCP 80 ne correspond donc pas à la règle. Dans le scénario du projet, aucun autre contrat ne l’autorise. C’est une analyse de la politique définie, sans mesure de trafic réel.

### 4.3 — Comment rapprocher l’interface APIC du JSON ?

Le tableau indique les correspondances attendues à vérifier dans l’interface. J’ai ouvert le [tableau de bord APIC](captures/N4/00b-tableau-apic.webp). Il montre l’état général du système. Le 27 décembre, avant le déploiement, la [recherche d’Atlas-E59](captures/N4/00c-recherche-initiale.webp) dans Tenants a affiché « No matching objects found ». Après le déploiement réel, j’ai retrouvé le tenant dans la [liste](captures/N4/05-reel-liste.png) et son [arbre](captures/N4/06-reel-arbre.png). Le 29 décembre, après suppression et redéploiement, il est [revenu dans la liste](captures/N4/08-reel-tenant-recree.png).

| Objet du modèle | Élément à retrouver dans le tenant Atlas-E59 |
|---|---|
| `fvCtx` | VRF `vrf-prod` |
| `fvBD` et `fvSubnet` | Bridge domain `bd-boutique` et passerelle `10.159.1.1/24` |
| `fvAp` et `fvAEPg` | Profil `boutique` contenant les deux EPG `web` et `db` |
| `vzBrCP` et `vzFilter` | Contrat `web-vers-db` et filtre `postgresql` |

### 4.4 — Quelle différence avec le routeur ?

Au niveau 3, la cible est une interface déterminée d’un routeur. Le programme précise son nom et son adresse. Au niveau 4, le modèle décrit une application, ses groupes et leurs relations. L’APIC est chargé d’appliquer cette politique aux équipements de la fabric. La relecture de la politique permet de contrôler sa présence. Un test de bout en bout serait nécessaire pour confirmer le trafic réel.

## Niveau 5 • Démonstration

[Relance et nettoyage](captures/N5/01-relance.webp) · [Tests](captures/N5/02-tests.webp) · [Git](captures/N5/03-git.webp)

### Déploiement, relance et nettoyage

Le [compteur d’écritures locales](captures/N5/05-cycle-local.webp) passe de deux au premier déploiement à zéro au second. Sur mon poste, la seconde exécution indique « déjà là » pour les deux objets. Après nettoyage, les deux états indiquent « absent ». Le [journal de répétition](captures/N5/essai-local.md) montre les étapes obtenues avec `PLAN_B=1`.

| Commande | Loopback159 | Atlas-E59 |
|---|---|---|
| `etat` initial | Absente | Absent |
| `deployer` | Créée et relue à l’adresse 10.100.59.1/32 | Créé, cinq objets principaux relus |
| `deployer`, deuxième passage | Déjà présente, pas de nouveau PUT | Déjà présent, pas de nouveau POST de configuration |
| `etat` | Conforme | Conforme |
| `nettoyer` puis `etat` | Absence vérifiée | Absence vérifiée |

L’orchestrateur commence par examiner les deux ressources. Il s’arrête en cas de conflit et ne crée que les éléments manquants. On peut ainsi reprendre un déploiement interrompu sans dupliquer la partie déjà réussie. Le test de répétition contrôle que les fonctions d’écriture ne sont pas rappelées au second passage.

Les [tests automatiques](test_atlas.py) vérifient aussi qu’une deuxième demande de nettoyage est sans effet et qu’un objet modifié est préservé. Ces résultats restent locaux. La [démonstration sur les sandboxes](captures/N5/demonstration.md) reste à réaliser.
