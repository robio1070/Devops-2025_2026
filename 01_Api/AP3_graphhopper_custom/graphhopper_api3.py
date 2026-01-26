import requests

API_KEY = "45804ee4-d589-49e8-ab00-09ef2748f76f"

start = "50.8503,4.3517"   # Brussels
end = "51.0543,3.7174"     # Ghent

url = "https://graphhopper.com/api/1/route"

params = {
    "point": [start, end],
    "vehicle": "car",
    "key": API_KEY
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    distance = data["paths"][0]["distance"] / 1000
    time = data["paths"][0]["time"] / 60000
    print(f"Afstand: {distance:.2f} km")
    print(f"Tijd: {time:.1f} minuten")
else:
    print("Fout bij API-call")
    print("Status code:", response.status_code)
    print(response.text)
