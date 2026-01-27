# DI1 – Lab 6.2.7  
Build a Sample Web App in a Docker Container

In deze oefening wordt een eenvoudige Flask webapplicatie
gecontaineriseerd met Docker. De focus ligt op het bouwen van een Docker
image, het starten van een container en het testen van de applicatie
via poortmapping.

---

## 🎯 Doel van de oefening
- Een Flask webapplicatie uitvoeren in een Docker container  
- Werken met Dockerfile en Docker CLI  
- Gebruik maken van bash scripting voor automatisatie  
- Controleren of een container correct draait en bereikbaar is  

---

## ▶️ Applicatie bouwen en starten

De applicatie wordt gestart via een bash script dat automatisch:
- een Docker image bouwt
- een container start
- poort 8080 publiceert

Commando:
```bash
bash sample-app.sh
