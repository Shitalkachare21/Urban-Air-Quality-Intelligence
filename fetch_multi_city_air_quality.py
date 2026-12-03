import requests
import pandas as pd

cities = {
    "Mumbai": {"latitude": 19.0760, "longitude": 72.8777},
    "Delhi": {"latitude": 28.6139, "longitude": 77.2090},
    "Pune": {"latitude": 18.5204, "longitude": 73.8567},
    "Bengaluru": {"latitude": 12.9716, "longitude": 77.5946}
}

all_city_data = []

for city, coordinates in cities.items():

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": coordinates["latitude"],
        "longitude": coordinates["longitude"],
        "hourly": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone,us_aqi,european_aqi",
        "past_days": 7,
        "forecast_days": 1,
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(url, params=params)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["hourly"])

    df["city"] = city

    all_city_data.append(df)

    print(f"{city} data fetched successfully!")

# Combine all cities
final_df = pd.concat(all_city_data, ignore_index=True)

# Arrange columns
final_df = final_df[
    [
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
]

# Save combined dataset
final_df.to_csv("multi_city_air_quality.csv", index=False)

print("\nMulti-city dataset created successfully!")
print("Total records:", len(final_df))
print(final_df.head())