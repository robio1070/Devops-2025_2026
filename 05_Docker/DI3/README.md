# DI3 – Eigen image-experiment (SQL)

In deze oefening werd een SQL-database opgestart in een Docker container.
De focus ligt op het uitvoeren en beheren van een database container,
het werken met environment variables en het testen van de database via
Docker CLI.

---

## 🎯 Doel van de oefening
- Een database container starten met Docker
- Werken met environment variables voor configuratie
- Controleren of de database correct draait
- Verbinden met de database via `docker exec`

---

## Probleem tijdens de uitvoering

Bij het gebruik van **MySQL 8** trad volgende fout op:

Can't create thread to handle bootstrap
Data Dictionary initialization failed
MySQL Server Aborting


Deze fout werd veroorzaakt door **beperkte resources (threads/geheugen)**
in de DEVASC-VM. MySQL 8 vereist meer resources en kon hierdoor niet
correct initialiseren.

---

## Oplossing

De oplossing bestond uit het gebruik van **MySQL 5.7**, een lichtere en
stabielere versie die correct functioneert binnen de beperkingen van
de DEVASC-omgeving.

---

## Database container starten

```bash
docker run -d \
  --name di3-mysql \
  -e MYSQL_ROOT_PASSWORD=root \
  -e MYSQL_DATABASE=labdb \
  mysql:5.7