# Atlas E59 · Mes captures

Le dossier contient **39 pièces visuelles** réparties entre les six niveaux. Les fichiers de données et rapports sous N1 et N2 sont des copies de preuve issues du plan B, pas des captures d’équipements réels. La preuve finale de 16 tests est conservée sous forme de [transcription expurgée](N5/06-pytest-final.md). La capture source affichait un chemin Windows personnel ; elle a été retirée plutôt que masquée par un calque réversible.

J’ai exécuté les six niveaux sur mon ordinateur en plan B. Les captures des 26 et 27 décembre 2026 distinguent les échanges avec Cisco des réponses d’entraînement. Les recadrages et les masques protègent les données d’accès et les chemins personnels. Les fichiers Markdown d’essai dans les sous-dossiers proviennent d’une vérification hors ligne séparée.

## N0 · Campus et authentification

Postman local le 26 décembre. Les deux dernières images montrent le refus sur DevNet le lendemain.

<details>
<summary>Demande locale · image(20261226-144201).webp</summary>

![Demande locale](N0/01-post.webp)

</details>

<details>
<summary>Réponse locale masquée · image(20261226-144211).webp</summary>

![Réponse locale masquée](N0/02-jeton-masque.webp)

</details>

<details>
<summary>Inventaire Postman · image(20261226-144604).webp</summary>

![Inventaire Postman](N0/03-inventaire.webp)

</details>

<details>
<summary>Refus volontaire sans jeton · image(20261226-145214).webp</summary>

![Refus volontaire sans jeton](N0/04-sans-jeton.webp)

</details>

<details>
<summary>Filtre par nom · image(20261226-145445).webp</summary>

![Filtre par nom](N0/05-filtre.webp)

</details>

<details>
<summary>Résultat filtré · image(20261226-145453).webp</summary>

![Résultat filtré](N0/06-resultat.webp)

</details>

<details>
<summary>Réservation active et échec d’authentification · image(20261227-162538).webp</summary>

![Réservation active et échec d’authentification](N0/07-reservation.webp)

</details>

<details>
<summary>POST refusé, HTTP 401 · image(20261227-162331).webp</summary>

![POST refusé, HTTP 401](N0/08-refus.webp)

</details>

## N1 · Inventaire Python

[Copie du CSV d’inventaire en plan B](N1/inventaire.csv).

<details>
<summary>27/12/2026 · 20 h 45 · Exécution personnelle en mode DEVNET, arrêt au contrôle TLS</summary>

![Message de vérification TLS du script](N1/04-inventaire-tls.webp)

</details>

<details>
<summary>27/12/2026 · 20 h 42 · Nouvelle réservation Catalyst Center, échec dans I/O</summary>

![Authentication failed dans Quick Access](N1/03-catalyst-2042.webp)

</details>

Le tableau de cinq équipements et le CSV proviennent du plan B.

<details>
<summary>Exécution de l’inventaire · Screenshot 2026-12-27 184153.png</summary>

![Exécution de l’inventaire](N1/01-inventaire.webp)

</details>

<details>
<summary>Export ouvert dans Excel · image(20261227-185444).png</summary>

![Export ouvert dans Excel](N1/02-excel.webp)

</details>

## N2 · Supervision

[Copie du rapport de santé au seuil 80 en plan B](N2/rapport_sante.md).

Le score reste à 75. Changer le seuil ne modifie pas les mesures.

<details>
<summary>Rapport, seuil 80 · Screenshot 2026-12-27 184316.png</summary>

![Rapport, seuil 80](N2/01-seuil80.webp)

</details>

<details>
<summary>Rapport, seuil 100 · Screenshot 2026-12-27 184341.png</summary>

![Rapport, seuil 100](N2/02-seuil100.webp)

</details>

## N3 · Routeur IOS XE

Les quatre premières preuves concernent les essais réels. Les suivantes présentent la simulation de Loopback159.

<details>
<summary>Nom du routeur, 404 · Screenshot 2026-12-27 173447.png</summary>

![Nom du routeur, 404](N3/01-nom-404.webp)

</details>

<details>
<summary>Interfaces, 404 · Screenshot 2026-12-27 173615.png</summary>

![Interfaces, 404](N3/02-interfaces-404.webp)

</details>

<details>
<summary>Racine RESTCONF, 404 · Screenshot 2026-12-27 174024.png</summary>

![Racine RESTCONF, 404](N3/03-restconf-404.webp)

</details>

<details>
<summary>Test TCP 830 · Screenshot 2026-12-27 174333.png</summary>

![Test TCP 830](N3/04-port830.webp)

</details>

<details>
<summary>Avant la création, deux PUT simulés et relecture · Screenshot 2026-12-27 184542.png</summary>

![Avant la création, deux PUT simulés et relecture](N3/05-creation.webp)

</details>

<details>
<summary>XML adapté, état après création et suppression · Screenshot 2026-12-27 184603.png</summary>

![XML adapté, état après création et suppression](N3/06-netconf.webp)

</details>

<details>
<summary>Dernière lecture après suppression · Screenshot 2026-12-27 184618.png</summary>

![Dernière lecture après suppression](N3/07-apres.webp)

</details>

## N4 · Datacenter ACI

<details>
<summary>27/12/2026 · Réservation ACI active et statut OK dans I/O</summary>

![Statut de la réservation](N4/00-reservation.webp)

</details>

<details>
<summary>27/12/2026 · Session web APIC, System → Dashboard</summary>

![Tableau de bord APIC](N4/00b-tableau-apic.webp)

</details>

<details>
<summary>27/12/2026 · État initial dans Tenants, aucun résultat pour Atlas-E59</summary>

![Recherche avant déploiement](N4/00c-recherche-initiale.webp)

</details>

<details>
<summary>27/12/2026 · Postman, refus TLS avant authentification</summary>

![POST aaaLogin interrompu, vérification SSL activée](N4/00d-postman-tls.webp)

</details>

Le [journal du 27 décembre](../README.md#journal-des-indisponibilités) reproduit l’erreur TLS transmise sous forme de texte lors du contrôle Python. La réservation ACI est active et l’interface web APIC est consultable. Le déploiement réel est venu ensuite : [déploiement](N4/03-reel-deploiement.png) · [relecture](N4/04-reel-verification.png) · [liste des tenants](N4/05-reel-liste.png) · [arbre](N4/06-reel-arbre.png). Chemin masqué et avertissements TLS retirés par recadrage sur les deux premières.

Dans le plan B local, le tenant E59 est ajouté aux six exemples, puis supprimé et recréé. Le terminal affiche « POST simulé ». Le cycle réel du 29/12/2026 est présenté ci-dessous.

### Cycle réel du 29/12/2026

[Suppression puis recréation](N4/07-reel-suppression-recreation.png) · [Tenant recréé dans l’APIC](N4/08-reel-tenant-recree.png) · [Nettoyage final](N4/09-reel-nettoyage.png). Le chemin Windows est masqué.

<details>
<summary>Liste, déploiement et contrôle du tenant · Screenshot 2026-12-27 184947.webp</summary>

![Liste, déploiement et contrôle du tenant](N4/01-tenant.webp)

</details>

<details>
<summary>Suppression, recréation et nettoyage · Screenshot 2026-12-27 185002.webp</summary>

![Suppression, recréation et nettoyage](N4/02-recreation.webp)

</details>

## N5 · Orchestration et qualité

La capture du cycle complet réunit deux contrôles hors ligne. Le premier montre le message affiché pour un 401 simulé au niveau 1. Le second mesure les écritures locales de chaque étape au niveau 5.

<details>
<summary>27/12/2026 · N1 et N5 · Refus simulé, deux déploiements puis nettoyage</summary>

![Cycle complet en plan B](N5/05-cycle-local.webp)

</details>

<details>
<summary>Seconde exécution, état conforme puis nettoyage · Screenshot 2026-12-27 185131.webp</summary>

![Seconde exécution, état conforme puis nettoyage](N5/01-relance.webp)

</details>

<details>
<summary>Dix tests unittest réussis · Screenshot 2026-12-27 185142.webp</summary>

![Dix tests unittest réussis](N5/02-tests.webp)

</details>

<details>
<summary>Contrôles Git de .env · image(20261227-193606).webp</summary>

![Contrôles Git de .env](N5/03-git.webp)

</details>

<details>
<summary>Bonus · pytest en plan B, 10 tests et 3 sous-tests réussis · 27/12/2026</summary>

![Résultat de pytest sous Windows](N5/04-pytest.webp)

</details>

<details>
<summary>Suite finale · 16 tests réussis · 27/12/2026</summary>

[Consulter la transcription expurgée des 16 tests](N5/06-pytest-final.md).

</details>
