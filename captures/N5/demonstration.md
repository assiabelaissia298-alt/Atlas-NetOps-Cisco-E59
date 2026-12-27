# Démonstration de cinq minutes · Atlas E59

L’énoncé prévoit une démonstration filmée sur les sandboxes réelles. La répétition locale permet de préparer le déroulé. Si un service reste inaccessible, conserver le message daté et demander au formateur comment présenter la partie bloquée.

## Vérifications avant enregistrement

- Fermer le fichier `.env`, masquer les variables Postman et les identifiants des portails. Filmer le terminal et les objets utiles uniquement.
- Vérifier la réservation, les autorisations et les lectures du routeur et de l’APIC. Utiliser exclusivement les objets E59. Ne pas lancer une écriture si l’état est inconnu ou en conflit.
- Lancer chaque commande séparément depuis la racine du projet avec l’environnement Python activé. Lire la sortie avant de poursuivre. Le bandeau indique le mode d’exécution.

## Déroulé à adapter aux résultats observés

| Temps | Écran | Point à expliquer |
|---|---|---|
| 0 min 00 à 0 min 25 | Aide de `python atlas.py -h` | L’outil rassemble l’inventaire, la supervision et la configuration de deux objets personnels. Nommer le mode et les limites de la séance. |
| 0 min 25 à 0 min 55 | `python atlas.py etat` | Lire l’état de la Loopback et du tenant avant toute modification. Une lecture impossible ne signifie pas que l’objet est absent. |
| 0 min 55 à 2 min 10 | `python atlas.py deployer` | Montrer l’IP de Loopback159, la VRF, le bridge domain, les EPG et le contrat PostgreSQL. Expliquer la relecture après écriture. |
| 2 min 10 à 3 min 00 | `python atlas.py deployer` | Comparer les deux passages. Quand les objets sont conformes, l’outil les conserve. Une relance après interruption ne doit pas créer de doublon. |
| 3 min 00 à 3 min 40 | `python atlas.py etat` | Expliquer ce que vérifie « conforme ». La présence de la politique ne prouve pas que des paquets ont circulé. |
| 3 min 40 à 4 min 35 | `python atlas.py nettoyer` | Montrer la suppression des seuls objets E59 et les relectures. |
| 4 min 35 à 5 min 00 | `python atlas.py etat` | Lire le résultat final, signaler toute limite et conclure sur l’idempotence. |

## Preuves restant à obtenir

- **Niveau 1** — Si le contrôleur redevient accessible, conserver la sortie de l’inventaire sur la sandbox et celle de l’essai d’erreur demandé. Ne pas filmer la saisie des identifiants. En plan B, changer le mot de passe est sans effet.
- **Niveau 3** — Les échecs RESTCONF et NETCONF sont documentés. Les contrôles réels avant et après création ainsi que la lecture CLI restent à effectuer si le service revient. La transcription locale figure dans [l’essai routeur](../N3/essai-local.md).
- **Niveau 4** — Dans la sandbox ACI, vérifier l’accès en lecture puis capturer l’arbre du tenant, la suppression et le redéploiement, puis le tenant recréé dans l’interface. Supprimer les objets à la fin et contrôler l’absence du tenant. Aucune panne de l’APIC n’a encore été établie.
- **Niveau 5** — Filmer le déroulé et vérifier le son, la lisibilité et l’absence de secrets. Après les opérations réelles, désactiver l’autorisation d’écriture et consigner le nettoyage dans le README.
