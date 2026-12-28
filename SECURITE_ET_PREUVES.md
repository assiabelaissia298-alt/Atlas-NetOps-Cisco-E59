# Sécurité, preuves et périmètre de validation · E59

Ce document fixe une règle de présentation : **une preuve doit montrer exactement ce qui a été exécuté**, sur quel environnement et avec quel résultat. Une simulation réussie n'est jamais présentée comme une écriture sur un équipement Cisco.

## 1. Matrice de validation

| Périmètre | Observation réellement documentée | Travail réalisé | Formulation défendable |
|---|---|---|---|
| Catalyst Center / niveau 0 | Réservation active, échec d'authentification dans I/O et réponse HTTP 401 sur la demande de jeton. | Parcours Postman reproduit avec le serveur local et jeton fictif ; inventaire et supervision réalisés avec les données plan B. | « L'accès au contrôleur a échoué pendant mes essais. J'ai conservé les preuves d'erreur et validé le traitement applicatif avec le jeu de données de secours. » |
| Inventaire / niveau 1 | Le tableau de cinq équipements et le CSV sont issus du plan B. Le contrôle DEVNET s'est arrêté sur la validation TLS. | Export CSV, gestion des erreurs HTTP et tests hors ligne. | « L'export est vérifié sur les données fournies ; je ne revendique pas un inventaire récupéré en direct. » |
| Supervision / niveau 2 | Score 75, 57 clients et incidents issus des fichiers du plan B. | Rapports aux seuils 80 et 100, tri et tests des cas limites. | « Les règles de calcul et d'alerte sont vérifiées sur les données du kit. » |
| IOS XE / niveau 3 | Trois lectures RESTCONF ont renvoyé HTTP 404 ; le test TCP du port 830 a échoué. Le port 22 accessible ne prouve pas une session SSH authentifiée. | Cycle Loopback159 (création, relecture, répétition et suppression) exécuté en simulation locale. | « Le service de gestion n'était pas exploitable depuis mon poste ; le plan B démontre la logique de configuration et de contrôle, pas une modification réelle du routeur. » |
| ACI / niveau 4 | Refus TLS initial, puis déploiement HTTP 200, relecture et tenant visible dans l’APIC (captures `N4/03` à `N4/06`), vérification du certificat désactivée. | Déploiement réel ; suppression et recréation en plan B. | « Le tenant a été déployé et relu sur la sandbox ; la recréation réelle n’est pas documentée. » |
| Orchestration / niveau 5 | Le cycle capturé est une exécution locale. | Deux déploiements, contrôle d'idempotence, nettoyage, relecture finale et tests automatisés. | « Le cycle est reproductible en plan B ; aucune écriture distante n'est revendiquée. » |

**Important sur ACI :** les preuves du déploiement réel sont les fichiers `N4/03` à `N4/06`. Les captures `01-tenant.webp` et `02-recreation.webp` sont des sorties simulées. Dans `03` et `04`, le chemin Windows est masqué et les avertissements TLS répétés sont retirés par recadrage.

## 2. Captures à conserver et ordre de lecture

- **N0 :** `01-post.webp`, `02-jeton-masque.webp`, `03-inventaire.webp`, `04-sans-jeton.webp`, `05-filtre.webp`, `06-resultat.webp`, puis les deux preuves d'échec réel `07-reservation.webp` et `08-refus.webp`.
- **N1 :** `01-inventaire.webp` et `02-excel.webp` prouvent l'export en plan B ; `03-catalyst-2042.webp` et `04-inventaire-tls.webp` prouvent les limites d'accès.
- **N2 :** les deux rapports et leurs captures démontrent l'application des seuils au jeu de données local.
- **N3 :** commencer par les 404 et le port 830, puis montrer le cycle local de Loopback159.
- **N4 :** montrer réservation, tableau de bord, recherche initiale, erreur TLS, puis seulement ensuite les sorties locales de déploiement/recréation.
- **N5 :** montrer les tests, le cycle local et le nettoyage final. La vidéo sera ajoutée séparément après enregistrement.

## 3. Confidentialité des captures

Avant publication, contrôler chaque image à 100 % (y compris les coins, la barre d'adresse, les panneaux latéraux et les variables Postman).

1. Masquer intégralement les mots de passe, jetons, cookies, clés privées, en-têtes d'autorisation, valeurs de variables secrètes et identifiants de session.
2. Masquer les adresses e-mail, noms de compte personnels, chemins de profil Windows et informations sans rapport avec l'évaluation.
3. Préférer un rectangle opaque ou un flou fort irréversible, puis exporter une nouvelle image aplatie. Ne pas simplement placer un calque éditable au-dessus du secret.
4. Rouvrir le fichier exporté et vérifier qu'aucun caractère n'est récupérable. Ne pas publier l'original.
5. Ne jamais fabriquer une réponse Cisco, modifier un code HTTP, changer un résultat, ni transformer une sortie simulée en preuve réelle.
6. Si un secret a été publié, le considérer comme compromis et le renouveler. Le masquage d'une capture ne révoque pas le secret.

Les fichiers actuellement présents dans le dépôt doivent être revus visuellement avant de conclure qu'ils sont tous expurgés. Le nom `02-jeton-masque.webp` indique une intention de masquage, mais ne remplace pas cette vérification. La capture finale de pytest contenait un chemin Windows personnel. L'image source a été retirée de la branche de finalisation et remplacée par la transcription expurgée `captures/N5/06-pytest-final.md`. Les anciennes révisions Git peuvent encore contenir l'image : si ce chemin doit être supprimé de tout l'historique public, une purge d'historique coordonnée sera nécessaire.

## 4. Pièces ACI encore manquantes

La recréation après suppression et l’état final après nettoyage sur le service réel.

## 5. Contrôle final avant remise

- [ ] Aucun secret ni identifiant personnel dans les images, fichiers, commits ou historique public.
- [ ] Les légendes distinguent clairement Cisco réel, navigateur APIC et plan B local.
- [ ] Les résultats des tests sont datés et leur commande est indiquée.
- [ ] Le CSV et les rapports portent la mention plan B lorsqu'ils proviennent des fichiers du kit.
- [ ] Le nettoyage est démontré en simulation ; toute écriture réelle éventuelle est relue et documentée.
- [ ] La vidéo est ajoutée seulement après enregistrement et vérification de son contenu.

