# Fill in this file with the messages code from the Webex Teams exercise
import requests
import json
from authentication import access_token

url = "https://webexapis.com/v1/messages"

roomId = "Y2lzY29zcGFyazovL3VybjpURUFNOmV1LWNlbnRyYWwtMV9rL1JPT00vMjljMmVlYjAtZmJjNy0xMWYwLWE1NWItMjVhNDI4N2E3NWJh"

markdown = """
## Webex Zelfstudie 🚀

Dit is een **Markdown message** verstuurd via de Webex API.

- Python script
- REST API
- Lab 8.6.7

✅ Alles werkt correct
"""

headers = {
    "Authorization": f"Bearer {access_token}",
    "Content-Type": "application/json"
}

payload = {
    "roomId": roomId,
    "markdown": markdown
}

response = requests.post(url, headers=headers, json=payload)

print(json.dumps(response.json(), indent=4))
