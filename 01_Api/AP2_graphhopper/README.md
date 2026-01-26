# Lab 4.9.2 – GraphHopper Routing API

Dit lab demonstreert het gebruik van een externe REST API
(GraphHopper) via Python om route-informatie op te halen.

## Doel
- Leren werken met API-calls in Python
- Begrijpen hoe query parameters gebruikt worden
- JSON-responses verwerken
- Afstand en reistijd tussen twee locaties berekenen

## Gebruikte technologieën
- Python 3
- requests library
- GraphHopper REST API

## Werking
Het script stuurt een HTTP GET-request naar de GraphHopper API
met start- en eindpunt (coördinaten).
De API retourneert een JSON-response waarin afstand en reistijd
zijn opgenomen.

Deze waarden worden uit de response gehaald en geprint
naar de terminal.

## API
- Endpoint: https://graphhopper.com/api/1/route
- Authenticatie: API key via query parameter

## Uitvoer (voorbeeld)
- Afstand: 58.81 km
- Tijd: 52.8 minuten

## Run
```bash
python3 graphhopper_app.py
