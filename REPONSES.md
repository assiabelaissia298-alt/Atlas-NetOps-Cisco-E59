# Atlas Distribution • Carnet des 21 questions

Remplacer les invites par tes explications et tes mesures. Indiquer la source des observations.

## Niveau 0 • Postman • Catalyst Center

### 0.1 — Quelle méthode demande le jeton et pourquoi ?

<!-- Vérifie le verbe de la requête 1. Distingue l'émission d'un jeton de la lecture d'une ressource. -->

À compléter.

### 0.2 — Où passe le jeton ? Que faire à son expiration ?

<!-- Compare les en-têtes des requêtes 2 et 7. Explique comment obtenir un nouveau jeton. -->

À compléter.

### 0.3 — Combien d'équipements et lesquels sont injoignables ?

<!-- Note la source et la date. Compte les éléments de response et vérifie si la liste est paginée. Relève hostname et reachabilityStatus. -->

À compléter.

### 0.4 — Quel code reçoit la requête sans jeton ? Que signifie-t-il ?

<!-- Note le vrai code de la requête 7. Explique la différence avec un délai dépassé. -->

À compléter.

### 0.5 — Que signifient 200, 201, 204, 401 et 404 ?

<!-- Donne pour chaque code une phrase et un exemple possible dans le projet. -->

À compléter.

### 0.6 — Quelle clé porte la liste et quels sont trois champs d'un équipement ?

<!-- Ouvre le premier élément de la liste dans Body. Conserve les majuscules des noms de champs. -->

À compléter.

### Preuve complémentaire — Décrire un échange réussi

- Méthode et rôle
- URL, chemin et paramètres
- En-têtes et type d’authentification, valeurs secrètes masquées
- Code et signification
- Corps, clé utile, extrait expurgé et conclusion
- Capture et mode utilisé

## Niveau 1 • Inventaire Python

### 1.1 — Pourquoi définir timeout ?

<!-- Explique l’attente d’une réponse et ce que voit l’utilisateur si le serveur devient silencieux. -->

À compléter.

### 1.2 — Que fait raise_for_status() ?

<!-- Explique à quel moment on passe à la gestion d’erreur et pourquoi on le fait avant de lire le JSON. -->

À compléter.

### 1.3 — Pourquoi .env ?

<!-- Distingue la configuration privée du modèle public et vérifie git check-ignore .env. -->

À compléter.

### 1.4 — Quel risque présente verify=False en production ?

<!-- Distingue le chiffrement et la vérification de l’identité du serveur. -->

À compléter.

## Niveau 2 • Supervision

### 2.1 — Quelles différences entre les trois JSON ?

<!-- Écris le chemin des valeurs. Explique lequel t’a posé le plus de difficultés. -->

À compléter.

### 2.2 — Combien d’appels pour ton rapport et comment gagner du temps ?

<!-- Compte le jeton, les équipements et les trois ressources. Distingue un nouveau processus et la réutilisation d’un jeton valide. -->

À compléter.

### 2.3 — Quelle différence avec une supervision SNMP ?

<!-- Compare la collecte de compteurs par équipement et les indicateurs déjà regroupés par le contrôleur. -->

À compléter.

## Niveau 3 • Routeur IOS XE

### 3.1 — Quels codes as-tu reçus pour deux créations successives ?

<!-- Consigne les deux codes exacts. Vérifie si les deux appels ont réellement envoyé un PUT. -->

À compléter.

### 3.2 — Que changent PUT, PATCH et POST ?

<!-- Précise qui choisit la ressource cible et si le corps décrit un remplacement complet ou une modification partielle. -->

À compléter.

### 3.3 — Le même modèle YANG est-il utilisé en RESTCONF et NETCONF ?

<!-- Compare le nom, la description et l’IPv4 en JSON et XML. Cherche les modules ietf-interfaces et ietf-ip. -->

À compléter.

### 3.4 — Que montre la CLI en SSH ?

<!-- Copie ta sortie de show running-config interface Loopback1xx avant nettoyage. Commente l’adresse et le masque. -->

À compléter.

## Niveau 4 • Datacenter ACI

### 4.1 — Que fait le second déploiement ?

<!-- Compare le nombre de tenants et les objets avant et après. Explique l’intérêt d’une relance. -->

À compléter.

### 4.2 — Qui fournit et qui consomme le contrat ? Le flux HTTP passe-t-il ?

<!-- Compare fvRsProv, fvRsCons et le port de destination du filtre dans le modèle. -->

À compléter.

### 4.3 — Comment retrouver le JSON dans l’interface APIC ?

<!-- Relie deux classes de ton JSON aux noms et au chemin observés dans l’interface. -->

À compléter.

### 4.4 — Quelle différence avec le niveau 3 ?

<!-- Compare la configuration d’une interface et la description d'une politique appliquée par un contrôleur. -->

À compléter.

## Niveau 5 • Démonstration

Décrire l’état initial, les deux déploiements, la relecture et le nettoyage. Inscrire les écarts éventuels.

