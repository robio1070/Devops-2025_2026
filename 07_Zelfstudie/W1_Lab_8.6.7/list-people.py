import requests
import json

access_token = "ZDNjNzMzNDgtMDc1ZC00NjFkLWI0ZmQtMDVmNDEzNzljNDJiZDA3OTZmNDctNDY0_PE93_f38a68ae-62d2-4efe-910e-b830048bb652"

url = "https://webexapis.com/v1/people?email="
headers = {
    "Authorization": f"Bearer {access_token}"
}

response = requests.get(url, headers=headers)
print(json.dumps(response.json(), indent=4))
