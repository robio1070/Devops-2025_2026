# AP6 – REST API with curl (POST forms)

## Doel
Dit experiment toont hoe een REST API kan worden aangeroepen met `curl`
via een **POST request** met **form-urlencoded data**.

## API
- Service: GraphHopper Routing API
- Endpoint: https://graphhopper.com/api/1/route
- Methode: POST

## curl-commando

```bash
curl -X POST "https://graphhopper.com/api/1/route" \
  -d "point=50.8503,4.3517" \
  -d "point=51.0543,3.7174" \
  -d "vehicle=car" \
  -d "key=45804ee4-d589-49e8-ab00-09ef2748f76f"
