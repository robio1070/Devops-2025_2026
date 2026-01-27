# DI2 – Eigen image-experiment (Web Service)

In deze oefening werd een eigen Docker image gebouwd voor een eenvoudige
Flask webservice. De applicatie draait in een Docker container en is
bereikbaar via poort 8080.

---

##  Doel van de oefening
- Zelf een Dockerfile schrijven
- Een Docker image bouwen
- Een container starten met poortmapping
- De webservice testen via localhost

---

##  Probleem tijdens het builden

Tijdens het bouwen van de Docker image trad volgende fout op:

RuntimeError: can't start new thread
The command '/bin/sh -c pip install flask' returned a non-zero code: 2


Deze fout werd veroorzaakt door **beperkte resources (threads en geheugen)**
in de DEVASC-VM. Tijdens `pip install flask` probeert Python meerdere threads
te starten, wat in deze omgeving niet mogelijk is.
