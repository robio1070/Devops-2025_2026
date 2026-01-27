# DC1 – Run Containers Experiment

## Doel
In deze oefening werd geoefend met het **runnen en beheren van Docker containers** via de Docker CLI.
De focus ligt op het correct gebruiken van basiscommando’s zoals `docker run`, `exec`, `start`, `stop` en `rm`.

---

## Gebruikte Image
- **alpine:latest**  
Een lichte Linux image, ideaal voor testdoeleinden.

---

## Uitgevoerde Stappen

### 1. Container starten
Een interactieve Alpine-container werd gestart met een naam.

```bash
docker run -dit --name dc1-test alpine sh

2. Actieve containers bekijken
docker ps
docker ps -a

3. In de container werken

Er werd interactief ingelogd in de container.

docker exec -it dc1-test sh


Container verlaten met:

exit

4. Container stoppen en opnieuw starten
docker stop dc1-test
docker start dc1-test

5. Container verwijderen

Na het stoppen werd de container definitief verwijderd.

docker stop dc1-test
docker rm dc1-test


Controle:

docker ps -a