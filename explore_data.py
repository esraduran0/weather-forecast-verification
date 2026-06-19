import requests

url = "https://api.open-meteo.com/v1/forecast"

params = {
    # Hamburg coordinates
    "latitude": 53.5511, 
    "longitude": 9.9937, 
    "hourly": "temperature_2m",
    }

response = requests.get(url, params=params)
data = response.json()

print(response.url)
print(data)