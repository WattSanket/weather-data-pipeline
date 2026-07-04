-- creating table

CREATE OR REPLACE TABLE raw_api_data (
    json_payload VARIANT,
    ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

-- loading data

COPY INTO raw_api_data (json_payload)
FROM @my_s3_stage;

-- verify

SELECT * FROM raw_api_data LIMIT 5;
SELECT CURRENT_USER();
SELECT CURRENT_ACCOUNT(), CURRENT_REGION(), CURRENT_ORGANIZATION_NAME(), CURRENT_ACCOUNT_NAME();

TRUNCATE TABLE raw_api_data;