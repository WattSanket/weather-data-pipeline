-- Create Silver Table or curated table from the raw JSON data 

CREATE OR REPLACE TABLE weather_curated (

    city STRING,
    country STRING,
    temperature FLOAT,
    humidity INTEGER,
    pressure INTEGER,
    weather STRING,
    wind_speed FLOAT,
    observation_time TIMESTAMP_NTZ,
    ingested_at TIMESTAMP

);

-- loading from JSON to curated table

INSERT INTO weather_curated
SELECT
    json_payload:name::STRING,
    json_payload:sys.country::STRING,
    json_payload:main.temp::FLOAT,
    json_payload:main.humidity::INTEGER,
    json_payload:main.pressure::INTEGER,
    json_payload:weather[0].main::STRING,
    json_payload:wind.speed::FLOAT,
    TO_TIMESTAMP_NTZ(json_payload:dt::INTEGER),
    ingested_at
FROM raw_api_data;

SELECT *
FROM weather_curated;