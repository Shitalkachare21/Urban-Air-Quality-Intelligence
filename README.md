# 🌍 Urban Air Quality Intelligence

## 📌 Project Overview

Urban Air Quality Intelligence is a cloud-based data analytics project focused on collecting, processing, and analyzing air quality data across multiple Indian cities.

The project integrates Python API data extraction, AWS cloud services, Amazon Athena SQL, and Power BI to transform raw air quality data into meaningful insights.

## 📊 Dashboard Preview

![Urban Air Quality Intelligence Dashboard](Urban_Air_Quality_Intelligence_Dashboard.png)

## 🛠️ Technologies Used

- Python
- Pandas
- Requests
- Open-Meteo Air Quality API
- AWS S3
- AWS Glue
- Amazon Athena
- SQL
- Microsoft Power BI

## 🔄 Project Workflow

1. Extract air quality data using Python and Open-Meteo API.
2. Collect historical and forecast data for multiple Indian cities.
3. Store raw CSV datasets in Amazon S3.
4. Use AWS Glue Crawlers to discover schemas and create catalog tables.
5. Analyze and query datasets using Amazon Athena.
6. Create processed datasets for further analysis.
7. Build an interactive Power BI dashboard to visualize insights.

## 🌆 Cities Analyzed

- Delhi
- Mumbai
- Pune
- Bengaluru

## 📈 Dataset Overview

- **Total Cities:** 4
- **Total Records:** 768
- **Records per City:** 192
- **Data Period:** 7 past days and 1 forecast day
- **Data Frequency:** Hourly

## 📊 Air Quality Parameters

- PM2.5
- PM10
- Carbon Monoxide
- Nitrogen Dioxide
- Sulphur Dioxide
- Ozone
- US AQI
- European AQI

## 📂 Project Files

| File | Description |
|---|---|
| `fetch_air_quality.py` | Python API data extraction for Mumbai |
| `fetch_multi_city_air_quality.py` | Multi-city data extraction |
| `multi_city_air_quality.csv` | Combined multi-city dataset |
| `mumbai_air_quality.csv` | Mumbai air quality dataset |
| `urban_air_quality_final.csv` | Final air quality dataset |
| `queries.sql` | Amazon Athena SQL queries |
| `Urban_Air_Quality_Intelligence.pbix` | Power BI dashboard |
| `Urban_Air_Quality_Intelligence_Dashboard.png` | Dashboard preview |

## ⚙️ Python Script Features

- API integration using Python Requests.
- Data processing using Pandas.
- API timeout and exception handling.
- API response and required-column validation.
- Duplicate record removal.
- CSV export for analytics.

## 🎯 Project Objectives

- Analyze air pollution across multiple Indian cities.
- Compare AQI levels and pollution indicators.
- Explore trends in PM2.5 and PM10.
- Use cloud-based data processing and analytics.
- Present meaningful insights through an interactive dashboard.

## 👩‍💻 Author

**Shital Kachare**

Data Analytics & Data Science Portfolio Project

[GitHub](https://github.com/Shitalkachare21)
