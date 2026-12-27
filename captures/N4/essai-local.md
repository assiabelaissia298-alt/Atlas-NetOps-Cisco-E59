# Datacenter · vérification du modèle E59

Exécution locale sur les données de l’atelier, sans connexion à l’APIC. La première liste contient six tenants. Les deux déploiements successifs laissent sept tenants. La suppression suivie du redéploiement permet de vérifier la recréation, puis le nettoyage rétablit la liste de départ. La capture dans l’interface APIC reste à réaliser sur la sandbox.

~~~text
$ python datacenter.py lister
[SIMULATION LOCALE] E59
6 tenants : common, infra, mgmt, Heroes, SnV, Atlas-E07

$ python datacenter.py deployer
[SIMULATION LOCALE] E59
POST simulé
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

$ python datacenter.py lister
[SIMULATION LOCALE] E59
7 tenants : common, infra, mgmt, Heroes, SnV, Atlas-E07, Atlas-E59

$ python datacenter.py deployer
[SIMULATION LOCALE] E59
POST simulé
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

$ python datacenter.py lister
[SIMULATION LOCALE] E59
7 tenants : common, infra, mgmt, Heroes, SnV, Atlas-E07, Atlas-E59

$ python datacenter.py verifier
[SIMULATION LOCALE] E59
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

$ python datacenter.py supprimer
[SIMULATION LOCALE] E59
Atlas-E59 absent après relecture

$ python datacenter.py deployer
[SIMULATION LOCALE] E59
POST simulé
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

$ python datacenter.py verifier
[SIMULATION LOCALE] E59
fvAEPg db
fvAEPg web
fvBD bd-boutique
fvCtx vrf-prod
vzBrCP web-vers-db
Atlas-E59 • 5 objets attendus relus

$ python datacenter.py supprimer
[SIMULATION LOCALE] E59
Atlas-E59 absent après relecture

$ python datacenter.py lister
[SIMULATION LOCALE] E59
6 tenants : common, infra, mgmt, Heroes, SnV, Atlas-E07
~~~
