CREATE TABLE IF NOT EXISTS readings (
 machine_id TEXT NOT NULL, timestamp TEXT NOT NULL, temperature_c REAL NOT NULL,
 vibration_mm_s REAL NOT NULL, operating_hours INTEGER NOT NULL,
 PRIMARY KEY(machine_id,timestamp));
CREATE VIEW IF NOT EXISTS condition_metrics AS
WITH trends AS (
 SELECT *, LAG(temperature_c, 3) OVER (PARTITION BY machine_id ORDER BY timestamp) AS temp_3h_ago,
 LAG(vibration_mm_s, 3) OVER (PARTITION BY machine_id ORDER BY timestamp) AS vib_3h_ago
 FROM readings
), forecasts AS (
 SELECT *, ROUND(temperature_c + 2*(temperature_c-temp_3h_ago),2) AS projected_temp_6h,
 ROUND(vibration_mm_s + 2*(vibration_mm_s-vib_3h_ago),2) AS projected_vibration_6h FROM trends
)
SELECT *, CASE WHEN temperature_c>=75 OR vibration_mm_s>=7 THEN 'Critical'
 WHEN projected_temp_6h>=75 OR projected_vibration_6h>=7 OR temperature_c>=65 OR vibration_mm_s>=5 THEN 'Watch'
 ELSE 'Normal' END AS risk_status FROM forecasts;
