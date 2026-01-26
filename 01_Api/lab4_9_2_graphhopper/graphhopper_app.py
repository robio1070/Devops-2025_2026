import requests

API_KEY = "45804ee4-d589-49e8-ab00-09ef2748f76f"
BASE_URL = "https://graphhopper.com/api/1/route"

params = {
    "point": ["50.8503,4.3517", "51.2194,4.4025"],  # Brussel → Antwerpen
    "vehicle": "car",
    "locale": "nl",
    "key": API_KEY
}

response = requests.get(BASE_URL, params=params)

if response.status_code == 200:
    data = response.json()
    distance = data["paths"][0]["distance"] / 1000
    time = data["paths"][0]["time"] / 60000

    print(f"Afstand: {distance:.2f} km")
    print(f"Tijd: {time:.2f} minuten")
else:
    print("Fout bij API-call")
    print(response.status_code)
    print(response.text)
