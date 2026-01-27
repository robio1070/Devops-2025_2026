# DM1 – Docker Management Experiment

## Doel
In deze oefening werd geoefend met **Docker management-commando’s**.
De focus ligt niet op het bouwen van images, maar op het **beheren en
inspecteren van containers en images** via de Docker CLI.

---

## Gebruikte omgeving
- Docker Engine (DEVASC VM)
- Bestaande containers uit eerdere oefeningen (DI2 / DI3)

---

## Uitgevoerde Docker Management-commando’s

### 1. Overzicht van Docker images
```bash
docker images
Toont alle lokaal beschikbare Docker images.

2. Overzicht van containers
docker ps
docker ps -a
Geeft respectievelijk de draaiende containers en alle containers weer.

3. Logs van een container bekijken
docker logs di3-mysql
Toont de uitvoer en statusinformatie van de MySQL container.

4. Container inspecteren
docker inspect di3-mysql
Geeft gedetailleerde informatie over de containerconfiguratie,
netwerkinstellingen en volumes.

5. Resourcegebruik monitoren
docker stats
Toont live CPU- en geheugengebruik van actieve containers.

6. Container stoppen en opnieuw starten
docker stop di3-mysql
docker start di3-mysql
Beheert de levenscyclus van een Docker container.

7. Docker systeeminformatie en cleanup
docker system df
docker system prune -f