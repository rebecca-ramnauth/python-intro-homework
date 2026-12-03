
import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

headers = {"Authorization": f"Bearer {API_KEY}"}

response = requests.get(url, headers=headers)

print("Status code:", response.status_code)

data = response.json()

countries = data["data"]["objects"]

for country in countries[:10]:
    name = country["names"]["common"]

    print("Country:", name)