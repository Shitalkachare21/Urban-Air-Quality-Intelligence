
import requests
import pandas as pd

# City coordinates
cities = {
    "Mumbai": {"latitude": 19.0760, "longitude": 72.8777},
    "Delhi": {"latitude": 28.6139, "longitude": 77.2090},
    "Pune": {"latitude": 18.5204, "longitude": 73.8567},
    "Bengaluru": {"latitude": 12.9716, "longitude": 77.5946}
}

# Open-Meteo API URL
url = "https://air-quality-api.open-meteo.com/v1/air-quality"

# Required columns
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

all_city_data = []

try:
    # Fetch data for each city
    for city, coordinates in cities.items():

        print(f"\nFetching data for {city}...")

        params = {
            "latitude": coordinates["latitude"],
            "longitude": coordinates["longitude"],
            "hourly": (
                "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,"
                "sulphur_dioxide,ozone,us_aqi,european_aqi"
            ),
            "past_days": 7,
            "forecast_days": 1,
            "timezone": "Asia/Kolkata"
        }

        try:
            # Send API request
            response = requests.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()

            data = response.json()

            # Validate API response
            if "hourly" not in data or "time" not in data["hourly"]:
                raise ValueError("Hourly data not found.")

            # Convert response into DataFrame
            df = pd.DataFrame(data["hourly"])

            # Add city name
            df["city"] = city

            # Check required columns
            missing_columns = [
                col for col in columns if col not in df.columns
            ]

            if missing_columns:
                raise ValueError(
                    f"Missing columns: {missing_columns}"
                )

            # Arrange columns
            df = df[columns]

            # Store city data
            all_city_data.append(df)

            print(
                f"{city} data fetched successfully! "
                f"Records: {len(df)}"
            )

        except requests.exceptions.RequestException as e:
            print(f"API request failed for {city}: {e}")

        except (ValueError, KeyError) as e:
            print(f"Data processing failed for {city}: {e}")

    # Combine data from all successful cities
    if not all_city_data:
        raise ValueError("No city data was fetched successfully.")

    final_df = pd.concat(all_city_data, ignore_index=True)

    # Remove duplicate records
    final_df = final_df.drop_duplicates(
        subset=["city", "time"]
    )

    # Save combined dataset
    output_file = "multi_city_air_quality.csv"

    final_df.to_csv(output_file, index=False)

    # Display results
    print("\nMulti-city dataset created successfully!")
    print("Cities fetched:", final_df["city"].nunique())
    print("Total records:", len(final_df))
    print("File saved:", output_file)

    print("\nRecords by city:")
    print(final_df["city"].value_counts())

    print("\nFirst 5 records:")
    print(final_df.head())

except Exception as e:
    print("\nUnexpected error:", e)
