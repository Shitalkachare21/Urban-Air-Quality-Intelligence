
import requests
import pandas as pd

# Mumbai coordinates
latitude = 19.0760
longitude = 72.8777

# Open-Meteo Air Quality API
url = "https://air-quality-api.open-meteo.com/v1/air-quality"

# API parameters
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

try:
    # Fetch data from API
    print("Fetching Mumbai air quality data...")

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    # Check API response
    response.raise_for_status()

    data = response.json()

    # Validate hourly data
    if "hourly" not in data or "time" not in data["hourly"]:
        raise ValueError("Hourly air quality data not found in API response.")

    # Convert API response into DataFrame
    df = pd.DataFrame(data["hourly"])

    # Add city name
    df["city"] = "Mumbai"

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

    # Check for missing columns
    missing_columns = [
        col for col in columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in API response: {missing_columns}"
        )

    # Reorder columns
    df = df[columns]

    # Remove duplicate records
    df = df.drop_duplicates(subset=["city", "time"])

    # Export data to CSV
    output_file = "mumbai_air_quality.csv"
    df.to_csv(output_file, index=False)

    # Display results
    print("\nData extracted successfully!")
    print("City: Mumbai")
    print("Total records:", len(df))
    print("File saved:", output_file)

    print("\nFirst 5 records:")
    print(df.head())

except requests.exceptions.Timeout:
    print("Error: API request timed out. Please try again.")

except requests.exceptions.RequestException as e:
    print("API request failed:", e)

except (ValueError, KeyError) as e:
    print("Data processing error:", e)

except Exception as e:
    print("Unexpected error:", e)
