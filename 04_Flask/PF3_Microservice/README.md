# PF3 – Flask Microservice

## Beschrijving
Eenvoudige Flask microservice met een health-check endpoint.

## Endpoint
GET /health

## Voorbeeld response
{
  "service": "PF3 microservice",
  "status": "ok"
}

## Installatie
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
