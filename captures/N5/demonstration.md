# Démonstration Atlas E59 · 5 minutes

La consigne de la page 10 demande la sandbox réelle. Si les accès restent bloqués, faire valider une démonstration mixte ou en plan B avant de filmer. Garder le bandeau du mode visible et commenter les résultats affichés.

**Avant de filmer** — Ouvrir le terminal dans le dossier du projet, avec le venv actif. Agrandir le texte. Fermer les onglets privés et les notifications. Vérifier les droits sur les deux sandboxes. En cas d’état inconnu ou de conflit, s’arrêter avant toute écriture. Limiter la séance à Loopback159 et Atlas-E59.

| Temps | Commande à montrer | Ce que je peux dire |
|---|---|---|
| 0:00–0:25 | `python atlas.py -h` | « J’ai réuni l’inventaire, la supervision et la configuration dans un seul outil. Je vais montrer comment je vérifie les ressources avant et après un déploiement. » Annoncer le mode utilisé. |
| 0:25–0:55 | `python atlas.py etat` | « Je commence par lire l’état du routeur et du datacenter. » Lire les deux résultats. Si un objet existe déjà, le signaler. |
| 0:55–2:05 | `python atlas.py deployer` | « La cible côté routeur est Loopback159, avec l’adresse 10.100.59.1/32. Côté ACI, le contrat permet au groupe web de joindre la base PostgreSQL sur TCP 5432. » Montrer la relecture des cinq objets. L’outil affiche les étapes 1/3, 2/3 et 3/3. |
| 2:05–3:00 | `python atlas.py deployer` | « Je relance exactement la même commande. » Si « déjà là » apparaît, expliquer que le programme conserve les objets conformes. « C’est l’idempotence. Après une interruption, je peux relancer sans créer de doublons. » |
| 3:00–3:35 | `python atlas.py etat` | Lire l’état. « La vérification porte sur la configuration des objets. Pour confirmer le trafic, il faudrait un test entre les serveurs. » |
| 3:35–4:35 | `python atlas.py nettoyer` | « Le laboratoire est partagé. Je retire uniquement les objets de mon projet et je vérifie leur disparition. » Signaler toute erreur. |
| 4:35–5:00 | `python atlas.py etat` | Montrer l’état final. Si les deux objets sont absents, conclure sur le retour à l’état initial. Sinon, documenter ce qui reste à nettoyer. |

**Si le plan B est accepté** — « Le contrôleur a refusé ma demande de jeton et mes lectures du routeur ont échoué. Je présente ici une simulation locale. Je n’ai pas constaté de panne de l’APIC. » Adapter cette phrase au mode réellement montré.

Après l’enregistrement, vérifier que le son est clair, que les commandes restent lisibles et qu’aucun identifiant privé n’apparaît. Refermer l’autorisation d’écriture en fin de séance.
