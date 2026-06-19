import requests
import pandas as pd 

url = "https://api.open-meteo.com/v1/forecast"

params = {
    # Hamburg coordinates
    "latitude": 53.5511, 
    "longitude": 9.9937, 
    "hourly": "temperature_2m",
    }

response = requests.get(url, params=params)
data = response.json()

hourly = data["hourly"]

df = pd.DataFrame({
    "time": hourly["time"],
    "temperature_2m": hourly["temperature_2m"]
})

df["time"] = pd.to_datetime(df["time"])
print(df.dtypes)
print(df)
