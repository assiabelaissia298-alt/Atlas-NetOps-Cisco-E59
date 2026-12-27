# Atlas Distribution • Assia Belaissia • E59

## Installation

Dans le dossier atlas, créer un environnement Python ≥ 3.10 avec `python -m venv venv`.
Sous Windows, ouvrir cmd et utiliser `venv\Scripts\activate.bat`.
Sous Linux, utiliser `python3 -m venv venv` puis `source venv/bin/activate`.
Exécuter `python -m pip install -r requirements.txt`.
Copier .env.exemple vers .env sans remplacer les éventuels réglages privés déjà en place.

## Configuration

Les variables DNAC_URL et APIC_URL utilisent https://. XE_HOST reçoit le nom d’hôte seul.
Les paires USER et PASSWORD correspondent aux comptes de la session de laboratoire.
Garder les valeurs secrètes hors du dépôt. Vérifier les droits et l’identité du serveur avant toute modification.

- PLAN_B=1 utilise les fichiers fournis. Toute modification simulée doit être signalée.
- PLAN_B=0 utilise les API de la session Cisco.
- Dans les exemples guidés, ECRITURES reste vide en lecture. La valeur E59 permet les écritures Python uniquement lorsqu’elles sont autorisées sur la cible vérifiée.

## Commandes testées

Compléter cette section à chaque niveau. Indiquer le mode et les limites observées.

| Niveau | Commande | Résultat | Preuve |
|---|---|---|---|
| 0 | Postman | | |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

## Journal des indisponibilités réelles

| Date, heure et fuseau | Sandbox et action | Message exact sans secret | Solution et contrôle restant |
|---|---|---|---|

## Nettoyage de chaque séance

| Date | Objet personnel | Vérification après suppression | Résultat |
|---|---|---|---|

## Aides et sources utilisées

À compléter selon les consignes du cours.
