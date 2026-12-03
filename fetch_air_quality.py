import requests
import pandas as pd

# Mumbai coordinates
latitude = 19.0760
longitude = 72.8777

# API URL
url = "https://air-quality-api.open-meteo.com/v1/air-quality"

params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": [
        "pm10",
        "pm2_5",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone",
        "us_aqi",
        "european_aqi"
    ],
    "past_days": 7,
    "forecast_days": 1,
    "timezone": "Asia/Kolkata"
}

# Fetch data
response = requests.get(url, params=params)

if response.status_code == 200:

    data = response.json()

    # Convert JSON to DataFrame
    df = pd.DataFrame(data["hourly"])

    # Add city name
    df["city"] = "Mumbai"

    # Reorder columns
    columns = [
        "city",
        "time",
        "pm10",
        "pm2_5",
        "carbon_monoxide",
        "nitrogen_dioxide",
        "sulphur_dioxide",
        "ozone",
        "us_aqi",
        "european_aqi"
    ]

    df = df[columns]

    # Save data to CSV
    df.to_csv("mumbai_air_quality.csv", index=False)

    print("Data extracted successfully!")
    print("Total records:", len(df))
    print(df.head())

else:
    print("API Error:", response.status_code)
    