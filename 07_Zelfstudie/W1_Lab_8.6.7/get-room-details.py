# Fill in this file with the code to get room details from the Webex Teams exercise
import requests
import json
from authentication import access_token

roomId = "Y2lzY29zcGFyazovL3VybjpURUFNOmV1LWNlbnRyYWwtMV9rL1JPT00vMjljMmVlYjAtZmJjNy0xMWYwLWE1NWItMjVhNDI4N2E3NWJh"

url = f"https://webexapis.com/v1/rooms/{roomId}"

headers = {
    "Authorization": f"Bearer {access_token}"
}

response = requests.get(url, headers=headers)

print("STATUS:", response.status_code)
print(json.dumps(response.json(), indent=4))
