# Vérification du projet · Atlas E59

L’énoncé de douze pages fixe le rendu individuel au **30 décembre 2026**. Les pages 1 et 2 donnent le cadre, les pages 3 à 10 les exigences et le barème, puis les deux dernières pages attribuent les codes étudiants. E59 correspond à Loopback159, à 10.100.59.1/32 et au tenant Atlas-E59.

## Contrôle des livrables

| Niveau et pages | Critères vérifiés | Preuves et limites |
|---|---|---|
| 0 · p. 3 · 2 pts | Environnement, variables privées, Postman, POST du jeton, GET de la liste, refus volontaire, filtre par nom et analyse de l’échange | [Captures](captures/N0/). Les quatre échanges aboutissent localement avec un jeton fictif. La demande réelle de jeton échoue. Accès API à confirmer. |
| 1 · p. 3–5 · 3 pts | [inventaire.py](inventaire.py) expose jeton, lire et equipements. Cinq colonnes, export CSV séparé par des points-virgules et gestion des erreurs | [Terminal, Excel et CSV](captures/N1/). [Message HTTP 401 simulé](captures/N5/05-cycle-local.webp) vérifié sur mon poste. [Exécution personnelle en mode DEVNET](captures/N1/04-inventaire-tls.webp) interrompue par le contrôle TLS. L’inventaire en ligne et le refus avec un mot de passe volontairement erroné ne sont pas démontrés. |
| 2 · p. 5–6 · 3 pts | [sante.py](sante.py) réutilise l’inventaire, lit les trois ressources, gère −1, trie les incidents actifs et applique les trois critères d’alerte | [Rapport de santé et second rapport](captures/N2/) aux seuils 80 et 100. Score 75, 57 clients, un équipement injoignable et deux incidents urgents. |
| 3 · p. 6–7 · 4 pts | [routeur.py](routeur.py) calcule le nom et l’IP. Lecture, PUT limité à E59, vérification, get-config filtré, suppression répétable. Les quatre premières actions sont enchaînées par défaut. | [Avant, après et suppression](captures/N3/). Les codes 201 et 204 et l’adaptation XML sont simulés. Aucune sortie CLI réelle. L’interface de gestion reste hors du périmètre d’écriture. |
| 4 · p. 7–9 · 4 pts | [datacenter.py](datacenter.py) : session, liste, modèle complet en un POST, relecture et suppression | Réel : [déploiement HTTP 200](captures/N4/03-reel-deploiement.png), [relecture des cinq objets](captures/N4/04-reel-verification.png), [liste des tenants](captures/N4/05-reel-liste.png) et [arbre du tenant](captures/N4/06-reel-arbre.png). Cycle réel du 29/12 : [suppression puis recréation](captures/N4/07-reel-suppression-recreation.png), [tenant recréé dans l’APIC](captures/N4/08-reel-tenant-recree.png) et [nettoyage final](captures/N4/09-reel-nettoyage.png). |
| 5 · p. 9–10 · 2 pts | [atlas.py](atlas.py) propose les cinq commandes et l’aide. Contrôle avant écriture, relecture, deuxième déploiement et nettoyage répétable | [Relance, nettoyage et tests](captures/N5/). [Cycle complet en plan B](captures/N5/05-cycle-local.webp) avec 2 écritures au premier déploiement, 0 à la relance et 2 au nettoyage. [Vidéo de démonstration](https://drive.google.com/file/d/1IAhFQ7x6ZLNalQ25KxFEOBVZb2yH5GpD/view?usp=sharing). |
| Qualité · p. 2 et 10 · 2 pts | Installation, commandes, modèle de configuration, secrets exclus, objets personnels et nettoyage | [Contrôles Git](captures/N5/03-git.webp). Un commit par niveau. Absence finale constatée en simulation. Sur ACI, le tenant a été déployé en réel puis supprimé par mes soins, sans capture de la suppression. |

Les points indiquent le barème. Seul le formateur valide les équivalences du plan B. Des copies de preuve du CSV et du rapport sont placées sous `captures/N1/` et `captures/N2/` ; les sorties régénérables à la racine du projet restent exclues de Git par `.gitignore`.

## Les 21 questions

Chaque numéro renvoie à la même rubrique dans [REPONSES.md](REPONSES.md).

| Questions | Contenu vérifié dans l’ordre | Portée |
|---|---|---|
| 0.1 à 0.6 | POST, en-tête et expiration, inventaire, 401, cinq codes HTTP, liste et champs JSON | Six réponses et décomposition du GET réussi. |
| 1.1 à 1.4 | Délai, raise_for_status, .env, certificat TLS | Quatre réponses techniques. |
| 2.1 à 2.3 | Structures JSON, nombre d’appels et optimisation, comparaison SNMP | Trois réponses. Cinq appels théoriques en ligne, zéro en plan B. |
| 3.1 à 3.4 | Deux PUT, PUT/PATCH/POST, YANG et CLI | 3.1 et 3.3 illustrées hors ligne. Pour 3.4, seule l’invite SSH est attestée. |
| 4.1 à 4.4 | Relance, contrat, interface APIC et intention | 4.1 repose sur la simulation. 4.3 donne les correspondances ; le tenant est visible dans l’interface. |

## Justification du plan B

- **Catalyst Center** — Réservation active, échec dans I/O et 401 pendant la demande de jeton. L’accès était bloqué lors des essais. La cause reste indéterminée.
- **IOS XE** — Trois lectures RESTCONF ont reçu 404. Le test TCP 830 a échoué. L’énoncé permet explicitement le plan B pour NETCONF dans ce cas. Le port 22 accessible ne démontre pas une session SSH authentifiée.
- **ACI** — Python et Postman ont d’abord refusé le certificat autosigné ([journal](README.md#journal-des-indisponibilités)). Le déploiement a ensuite réussi sur le service réel avec la vérification désactivée. Le 29/12, le cycle réel est documenté : [suppression puis recréation](captures/N4/07-reel-suppression-recreation.png), [tenant recréé dans l’APIC](captures/N4/08-reel-tenant-recree.png) et [nettoyage final](captures/N4/09-reel-nettoyage.png).
- **Démonstration** — La page 10 demande la sandbox réelle. Si elle reste inaccessible, demander au formateur si une démonstration mixte ou locale documentée convient avant d’enregistrer.

## Historique et bonus

Initialisation `aee8e38` puis N0 `39eef42`, N1 `d878098`, N2 `e896b45`, N3 `80e13b7`, N4 `13484d0` et N5 `445ba0c`. Les preuves personnelles sont regroupées dans un commit documentaire ultérieur.

Le module commun et les onze fichiers du plan B correspondent au kit. Les données d’authentification fictives du kit sont des exemples pédagogiques. Les captures retenues ne montrent aucune valeur de jeton. Le contrôle de l’historique porte sur les révisions accessibles. Il ne couvre pas les fichiers privés restés sur le poste.

[Les dix tests initiaux](captures/N5/02-tests.webp) sont documentés sous unittest. Une exécution antérieure avec [pytest](captures/N5/04-pytest.webp), le 27/12/2026, montre 10 tests réussis en 0,89 s, avec trois sous-tests de gestion des erreurs. La suite finale étendue à 16 tests est documentée par [la transcription expurgée](captures/N5/06-pytest-final.md). Ansible et Webex sont facultatifs et ne sont pas revendiqués.

### Six contrôles complémentaires hors ligne

La suite complète a réussi dans une copie de travail isolée avec `python outils/verifier_local.py` (16 tests). La capture finale est référencée ci-dessus. Aucun de ces contrôles ne valide une connexion à Cisco.

| Niveau | Cas testé | Résultat vérifié |
|---|---|---|
| [N1](test_inventaire.py) | Refus 401 simulé au démarrage | Un seul POST, message explicite, aucune valeur confidentielle affichée et dernier CSV préservé. |
| [N2](test_atlas.py) | Deux mesures reçues dans le désordre | Le score le plus récent, 80, ne déclenche aucune alerte au seuil 80 et en déclenche une au seuil 81. |
| N3 | Tentative simulée de cibler l’interface de gestion | Le code refuse PUT et DELETE avant tout envoi. |
| N4 | Création avec un transport simulé | Un seul POST de configuration, suivi d’une vérification. Web consomme le contrat fourni par db. |
| N5 | La Loopback existe déjà | Le déploiement complète le tenant sans recréer la Loopback. |
| N5 | La suppression côté routeur échoue | Le tenant est nettoyé, l’erreur partielle est signalée et une relance termine le nettoyage. |
