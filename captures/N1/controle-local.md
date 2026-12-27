# Inventaire · contrôle hors ligne

Les résultats ci-dessous proviennent d’une exécution automatisée dans une copie de travail avec les réponses du plan B. Ils ne sont pas issus d’une session DevNet.

## Sortie de python inventaire.py

~~~text
[SIMULATION LOCALE] E59
Nom            Adresse IP    Modèle       Version    État
atlas-core-01  10.10.20.80   C9300-24U    17.9.4a    Reachable
atlas-acc-01   10.10.20.81   C9300-24U    17.9.4a    Reachable
atlas-acc-02   10.10.20.82   C9300-24U    17.9.4a    Unreachable
atlas-wlc-01   10.10.20.51   C9800-CL-K9  17.9.4     Reachable
atlas-ap-01    10.10.20.243  C9120AXE-E   17.9.4.27  Reachable
5 équipement(s) reçus • inventaire.csv
~~~

## Vérifications

La commande `python -m unittest -v test_inventaire` vérifie que le CSV se relit avec cinq colonnes et cinq équipements, dont un seul injoignable. Elle contrôle aussi que le terminal n’affiche pas le jeton.

Le second test remplace la réponse HTTP par un refus 401, puis reproduit un délai dépassé et une erreur de connexion. Le gestionnaire affiche pour le premier cas `HTTP 401 : identifiants refusés ou jeton expiré (POST)`. Aucun identifiant n’est envoyé.

**Limite de la preuve.** En plan B, les champs de connexion sont ignorés. Ce test vérifie le traitement des erreurs dans le programme. Lors de mon [essai sur DevNet](04-inventaire-tls.webp) du 27 décembre, la vérification du certificat a interrompu le script avant l’authentification. Cette capture montre la gestion d’une erreur TLS. Elle ne permet pas de conclure sur la validité des identifiants.
