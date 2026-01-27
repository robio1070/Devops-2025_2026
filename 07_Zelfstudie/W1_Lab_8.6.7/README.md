# W1 – Lab 8.6.7: Webex Zelfstudie (Python & REST API)

## Doel van de oefening
In deze zelfstudie werd gewerkt met de **Webex REST API** via **Python scripts**.
Het doel was om te leren werken met:
- authenticatie via access token
- REST API calls (GET en POST)
- JSON responses
- memberships en messages
- pagination via HTTP Link headers

---

## Gebruikte omgeving
- DEVASC VM
- Python 3
- Webex REST API
- Requests library

---

## Overzicht van de scripts

### authentication.py
Verifieert de Webex access token door het eigen gebruikersprofiel op te halen
via de endpoint `/v1/people/me`.

---

### list-people.py
Haalt personen op via de People API.
De People API vereist verplicht een filter (zoals email), anders geeft de API
een validatiefout.

---

### list-rooms.py
Haalt alle Webex rooms op waarin de gebruiker lid is.
Deze endpoint laat vrije listing toe en wordt later gebruikt voor pagination.

---

### create-rooms.py
Maakt een nieuwe Webex room aan via een POST request.
Deze room wordt gebruikt voor verdere tests in de lab.

---

### get-room-details.py
Haalt details op van een specifieke room via roomId.
De response kan beperkt zijn afhankelijk van het roomtype en gebruikersrechten.
Een minimale response is normaal gedrag.

---

### create-membership.py
Voegt een gebruiker toe aan een Webex room via email.
Na het aanmaken van een membership wordt deze zichtbaar via de memberships endpoint.

---

### list-memberships.py
Toont alle memberships van een specifieke room.
Aanvankelijk was de output leeg omdat de room nog geen extra leden bevatte.
Na het toevoegen van een gebruiker werd de membership correct weergegeven.

---

### create-markdown-message.py
Verstuurt een bericht naar een Webex room met Markdown formatting.
De API zet de Markdown automatisch om naar HTML.

---

### pagination.py
Toont pagination door gebruik te maken van de Rooms API met een `max` parameter.
De API geeft een HTTP Link header terug met een `rel="next"` URL.

---

### pagination-next.py
Gebruikt de URL uit de Link header om de volgende pagina met resultaten op te halen.
Dit bewijst correct gebruik van cursor-based pagination.

---

## Belangrijke inzichten
- Sommige Webex API endpoints vereisen verplichte parameters (zoals People).
- Pagination gebeurt via HTTP headers en niet via de response body.
- Een lege of beperkte response betekent niet noodzakelijk een fout.
- Memberships en messages zijn afhankelijk van bestaande rooms en leden.

---

## Testcommando’s
```bash
python3 authentication.py
python3 list-people.py
python3 list-rooms.py
python3 create-rooms.py
python3 get-room-details.py
python3 create-membership.py
python3 list-memberships.py
python3 create-markdown-message.py
python3 pagination.py
python3 pagination-next.py
