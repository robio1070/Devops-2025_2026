# AP5 – REST API experiment met curl

## Doel
In dit experiment wordt een REST API aangeroepen via de command line met behulp van `curl`.
De GraphHopper Routing API wordt gebruikt om de afstand en reistijd te berekenen tussen twee locaties.

## Gebruikte API
- Naam: GraphHopper Routing API
- Type: REST API
- Methode: GET
- Authenticatie: API key (query parameter)

## curl-commando
```bash
curl -G "https://graphhopper.com/api/1/route" \
  --data-urlencode "point=50.8503,4.3517" \
  --data-urlencode "point=51.0543,3.7174" \
  --data-urlencode "vehicle=car" \
  --data-urlencode "key=API_KEY"
