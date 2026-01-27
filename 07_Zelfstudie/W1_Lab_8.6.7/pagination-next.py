# Fill in this file with the code to get the next page of data from the Webex Teams exercise
import requests
import json
from authentication import access_token

next_url = "https://webexapis.com/v1/rooms?max=2&cursor=Y2lzY29zcGFyazovL3VzL1JPT00vYjhiZmNmNDAtOWFiZC0xMWYwLTlkNGQtOWJjY2EyZmNiNDky"

headers = {
    "Authorization": f"Bearer {access_token}"
}

response = requests.get(next_url, headers=headers)

print("STATUS:", response.status_code)
print(json.dumps(response.json(), indent=4))
