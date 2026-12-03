
# Urban Air Quality Intelligence

## Project Overview
Urban Air Quality Intelligence is a cloud-based data analytics project that collects, processes, and analyzes air quality data for multiple Indian cities.

The project uses Python API integration, AWS cloud services, Amazon Athena, and Power BI to analyze air pollution levels and generate meaningful insights.

## Technologies Used
- Python
- Air Quality API
- AWS S3
- AWS Glue
- Amazon Athena
- SQL
- Power BI

## Project Workflow
1. Extract air quality data using Python and API integration.
2. Store raw CSV data in Amazon S3.
3. Use AWS Glue Crawler to create tables in the Glue Data Catalog.
4. Query and analyze data using Amazon Athena SQL.
5. Create processed datasets for analysis.
6. Build an interactive Power BI dashboard.

## Dataset
The project includes air quality observations for:
- Mumbai
- Delhi
- Pune
- Bengaluru

Air quality parameters include:
- PM2.5
- PM10
- Carbon Monoxide
- Nitrogen Dioxide
- Sulphur Dioxide
- Ozone
- US AQI
- European AQI

## Repository Structure
- `python/` - Python API data extraction scripts
- `data/` - CSV datasets
- `powerbi/` - Power BI dashboard
- `athena/` - Athena SQL queries
- `screenshots/` - Dashboard screenshots

## Key Insights
The project compares air quality across multiple cities and analyzes pollution indicators using AQI and particulate matter measurements.

## Author
Data Analytics & Data Science Portfolio Project
