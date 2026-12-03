
-- ============================================
-- Urban Air Quality Intelligence
-- Amazon Athena SQL Queries
-- Database: urban_air_quality_db
-- ============================================

-- 1. Show all tables
SHOW TABLES;

-- 2. Preview Mumbai data
SELECT *
FROM mumbai
LIMIT 10;

-- 3. Check total records in Mumbai
SELECT COUNT(*) AS total_records
FROM mumbai;

-- 4. Mumbai average air quality
SELECT
    city,
    ROUND(AVG(pm2_5), 2) AS avg_pm2_5,
    ROUND(AVG(pm10), 2) AS avg_pm10,
    ROUND(AVG(us_aqi), 2) AS avg_us_aqi,
    ROUND(AVG(european_aqi), 2) AS avg_european_aqi
FROM mumbai
GROUP BY city;

-- 5. Daily air quality analysis
SELECT
    SUBSTR(time, 1, 10) AS analysis_date,
    ROUND(AVG(pm2_5), 2) AS avg_pm2_5,
    ROUND(AVG(pm10), 2) AS avg_pm10,
    ROUND(AVG(us_aqi), 2) AS avg_aqi
FROM mumbai
GROUP BY SUBSTR(time, 1, 10)
ORDER BY analysis_date;

-- 6. Top 10 observations with highest AQI
SELECT *
FROM mumbai
ORDER BY us_aqi DESC
LIMIT 10;

-- 7. Preview processed Mumbai data
SELECT *
FROM mumbai_processed
LIMIT 10;

-- 8. Compare air quality across cities
SELECT
    city,
    COUNT(*) AS total_records,
    ROUND(AVG(pm2_5), 2) AS avg_pm2_5,
    ROUND(AVG(pm10), 2) AS avg_pm10,
    ROUND(AVG(us_aqi), 2) AS avg_aqi,
    ROUND(AVG(european_aqi), 2) AS avg_european_aqi
FROM multicity_multi_city
GROUP BY city
ORDER BY avg_aqi DESC;

-- 9. Check processed data record count
SELECT
    city,
    COUNT(*) AS total_records,
    ROUND(AVG(us_aqi), 2) AS avg_aqi
FROM processed_mumbai
GROUP BY city;
