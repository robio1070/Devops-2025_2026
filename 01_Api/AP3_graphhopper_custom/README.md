# AP3 – Eigen API-experiment (GraphHopper)

## Beschrijving
Dit experiment is een eigen API-implementatie in Python, gebaseerd op de GraphHopper REST API.
Het script berekent de afstand en reistijd tussen twee locaties.

## Verschil met AP2
In tegenstelling tot AP2 (lab 4.9.2) is dit een eigen experiment:
- aparte folder en script
- eigen API-call structuur
- aangepaste output
- extra foutafhandeling bij API-calls

## Gebruikte technologieën
- Python 3
- requests library
- GraphHopper REST API
- JSON response parsing

## Werking
Het script stuurt een HTTP GET request naar de GraphHopper API met start- en eindlocatie.
Uit de JSON-response worden:
- afstand (in km)
- reistijd (in minuten)
gefilterd en weergegeven.

## Uitvoeren
```bash
python3 graphhopper_api3.py
