# Routeur · essai local E59

Sortie des commandes exécutées en plan B dans une copie de travail. Les deux codes du PUT sont produits par le simulateur. L’extrait XML adapte à E59 le fichier pédagogique E07. Aucun appel au routeur réel n’a eu lieu pendant cette séquence. Les lignes avant et après la création permettent de vérifier que les cinq interfaces initiales sont conservées et que seule Loopback159 s’ajoute.

~~~text
$ python routeur.py lire
[SIMULATION LOCALE] E59
Routeur : Cat8000V
Nom | Adresse / masque | Active (administratif) | Description
GigabitEthernet1 | 10.10.20.48/255.255.255.0 | True | MANAGEMENT INTERFACE - DON'T TOUCH ME
GigabitEthernet2 | — | False | Network Interface
GigabitEthernet3 | — | False | Network Interface
Loopback0 | 10.0.0.1/255.255.255.255 | True |
Loopback107 | 10.100.7.1/255.255.255.255 | True | Projet Atlas - etudiant E07

$ python routeur.py creer
[SIMULATION LOCALE] E59
PUT simulé 201 (création)
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59

$ python routeur.py creer
[SIMULATION LOCALE] E59
PUT simulé 204 (remplacement)
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59

$ python routeur.py verifier
[SIMULATION LOCALE] E59
Relue : Loopback159 10.100.59.1 255.255.255.255 Projet Atlas - etudiant E59

$ python routeur.py netconf
[SIMULATION LOCALE] E59
Exemple XML E07 adapté à E59, sans session SSH.
<interface xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
  <name>Loopback159</name>
  <description>Projet Atlas - etudiant E59</description>
  <type xmlns:ianaift="urn:ietf:params:xml:ns:yang:iana-if-type">ianaift:softwareLoopback</type>
  <enabled>true</enabled>
  <ipv4 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip">
    <address>
      <ip>10.100.59.1</ip>
      <netmask>255.255.255.255</netmask>
    </address>
  </ipv4>
  <ipv6 xmlns="urn:ietf:params:xml:ns:yang:ietf-ip"/>
</interface>

$ python routeur.py lire
[SIMULATION LOCALE] E59
Routeur : Cat8000V
Nom | Adresse / masque | Active (administratif) | Description
GigabitEthernet1 | 10.10.20.48/255.255.255.0 | True | MANAGEMENT INTERFACE - DON'T TOUCH ME
GigabitEthernet2 | — | False | Network Interface
GigabitEthernet3 | — | False | Network Interface
Loopback0 | 10.0.0.1/255.255.255.255 | True |
Loopback107 | 10.100.7.1/255.255.255.255 | True | Projet Atlas - etudiant E07
Loopback159 | 10.100.59.1/255.255.255.255 | True | Projet Atlas - etudiant E59

$ python routeur.py supprimer
[SIMULATION LOCALE] E59
Loopback159 absente après relecture

$ python routeur.py supprimer
[SIMULATION LOCALE] E59
Loopback159 déjà absente
~~~
