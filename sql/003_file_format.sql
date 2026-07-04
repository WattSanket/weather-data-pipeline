-- File format 

CREATE OR REPLACE FILE FORMAT my_json_format
TYPE = 'JSON'
STRIP_OUTER_ARRAY = TRUE
IGNORE_UTF8_ERRORS = TRUE;

-- External stage; acts as the bookmark for the s3 bucket 

CREATE OR REPLACE STAGE my_s3_stage
STORAGE_INTEGRATION = s3_api_integration
URL = 's3://sanket-batch-ingestion-bucket/'
FILE_FORMAT = my_json_format;

LIST @my_s3_stage;