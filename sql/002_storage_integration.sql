CREATE OR REPLACE STORAGE INTEGRATION s3_api_integration
TYPE = EXTERNAL_STAGE
STORAGE_PROVIDER = 'S3'
ENABLED = TRUE
STORAGE_ALLOWED_LOCATIONS = ('s3://sanket-batch-ingestion-bucket/')
STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::260851781440:role/snowflake_s3_role';

DESC INTEGRATION s3_api_integration;