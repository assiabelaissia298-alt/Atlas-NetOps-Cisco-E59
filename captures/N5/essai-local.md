# Démonstration E59 · répétition locale

Transcription de la séquence d’orchestration exécutée dans une copie isolée. Le plan B simule l’état des deux objets. La dernière lecture vérifie le nettoyage. La vidéo de cinq minutes sur les sandboxes reste à enregistrer.

~~~text
> python atlas.py etat
[SIMULATION LOCALE] E59
Routeur : absent
Datacenter : absent

> python atlas.py deployer
[SIMULATION LOCALE] E59
Déploiement d’Atlas-E59
PUT simulé 201 (création)
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59
Loopback159 créée
POST simulé
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus
Atlas-E59 créé
Vérification finale
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

> python atlas.py deployer
[SIMULATION LOCALE] E59
Déploiement d’Atlas-E59
Loopback159 déjà là
Atlas-E59 déjà là
Vérification finale
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

> python atlas.py etat
[SIMULATION LOCALE] E59
Routeur : conforme
Datacenter : conforme

> python atlas.py nettoyer
[SIMULATION LOCALE] E59
Loopback159 absente après relecture
Atlas-E59 absent après relecture

> python atlas.py etat
[SIMULATION LOCALE] E59
Routeur : absent
Datacenter : absent
~~~
