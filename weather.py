import os
import requests
import time
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("WEATHERAPI_KEY")

api_url = "https://api.weatherapi.com/v1/forecast.json"

zip_codes = [
    "90045",  # Los Angeles, CA
    "10001",  # New York, NY
    "60601",  # Chicago, IL
    "98101",  # Seattle, WA
    "33101",  # Miami, FL
    "77001",  # Houston, TX
    "85001",  # Phoenix, AZ
    "19101",  # Philadelphia, PA
    "78201",  # San Antonio, TX
    "92101",  # San Diego, CA
    "75201",  # Dallas, TX
    "95101",  # San Jose, CA
    "78701",  # Austin, TX
    "32099",  # Jacksonville, FL
    "43085",  # Columbus, OH
    "46201",  # Indianapolis, IN
    "28201",  # Charlotte, NC
    "94102",  # San Francisco, CA
    "80201",  # Denver, CO
    "20001",  # Washington, DC
]

forecast_days = 3

weather_results = []

for zip_code in zip_codes:
    params = {
        "key": API_KEY,
        "q": zip_code,
        "days": forecast_days
    }

    response = requests.get(api_url, params=params)
    data = response.json()

    city = data["location"]["name"]
    region = data["location"]["region"]

    for day in data["forecast"]["forecastday"]:
        weather_results.append({
            "zip_code": zip_code,
            "city": city,
            "region": region,
            "date": day["date"],
            "max_temp_f": day["day"]["maxtemp_f"],
            "min_temp_f": day["day"]["mintemp_f"],
            "avg_temp_f": day["day"]["avgtemp_f"],
            "condition": day["day"]["condition"]["text"],
            "avg_humidity": day["day"]["avghumidity"],
            "max_wind_mph": day["day"]["maxwind_mph"],
            "chance_of_rain": day["day"]["daily_chance_of_rain"],
        })

    print(f"{city}, {region}: {forecast_days} days collected")

    time.sleep(1)

df = pd.DataFrame(weather_results)

print(f"\n{df.shape[0]} rows x {df.shape[1]} columns\n")
print(df.to_string(index=False))

df.to_csv("weather_data.csv", index=False)
print("\nSaved to weather_data.csv")
