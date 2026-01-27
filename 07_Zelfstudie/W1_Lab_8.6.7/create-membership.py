import requests
import json
from authentication import access_token

url = "https://webexapis.com/v1/memberships"

roomId = "Y2lzY29zcGFyazovL3VybjpURUFNOmV1LWNlbnRyYWwtMV9rL1JPT00vMjljMmVlYjAtZmJjNy0xMWYwLWE1NWItMjVhNDI4N2E3NWJh"
personEmail = "testacout@gmail.com"

headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

payload = {
    "roomId": roomId,
    "personEmail": personEmail
}

response = requests.post(url, headers=headers, json=payload)

print(json.dumps(response.json(), indent=4))
