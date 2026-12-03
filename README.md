# 🌍 Urban Air Quality Intelligence

## 📌 Project Overview

Urban Air Quality Intelligence is a cloud-based data analytics project focused on collecting, processing, and analyzing air quality data across multiple Indian cities.

The project integrates Python API data extraction, AWS cloud services, Amazon Athena SQL, and Power BI to transform raw air quality data into meaningful insights.

## 📊 Dashboard Preview

![Urban Air Quality Intelligence Dashboard](Urban_Air_Quality_Intelligence_Dashboard.png)

## 🛠️ Technologies Used

- Python
- Air Quality API
- AWS S3
- AWS Glue
- Amazon Athena
- SQL
- Microsoft Power BI

## 🔄 Project Workflow

1. Extract air quality data using Python and API integration.
2. Store raw CSV datasets in Amazon S3.
3. Use AWS Glue Crawlers to discover schemas and create catalog tables.
4. Analyze and query datasets using Amazon Athena.
5. Create processed datasets for further analysis.
6. Build an interactive Power BI dashboard.

## 🌆 Cities Analyzed

- Delhi
- Mumbai
- Pune
- Bengaluru

## 📈 Air Quality Parameters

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
| `fetch_air_quality.py` | Python API data extraction |
| `fetch_multi_city_air_quality.py` | Multi-city data extraction |
| `multi_city_air_quality.csv` | Multi-city dataset |
| `mumbai_air_quality.csv` | Mumbai dataset |
| `urban_air_quality_final.csv` | Final air quality dataset |
| `queries.sql` | Amazon Athena SQL queries |
| `Urban_Air_Quality_Intelligence.pbix` | Power BI dashboard |
| `Urban_Air_Quality_Intelligence_Dashboard.png` | Dashboard preview |

## 🎯 Project Objectives

- Analyze air pollution across multiple cities.
- Compare AQI levels and pollution indicators.
- Explore trends in PM2.5 and PM10.
- Use cloud-based data processing and analytics.
- Present insights through an interactive dashboard.

## 👩‍💻 Author

**Data Analytics & Data Science Portfolio Project**
