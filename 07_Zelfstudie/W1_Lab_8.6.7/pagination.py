import requests
import json
from authentication import access_token

url = "https://webexapis.com/v1/rooms?max=2"

headers = {
    "Authorization": f"Bearer {access_token}"
}

response = requests.get(url, headers=headers)

print("STATUS:", response.status_code)
print("LINK HEADER:", response.headers.get("Link"))
print(json.dumps(response.json(), indent=4))
