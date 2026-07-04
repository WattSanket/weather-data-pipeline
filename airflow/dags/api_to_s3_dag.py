from datetime import datetime, timedelta
from airflow.hooks.base import BaseHook
from airflow.models import Variable

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.snowflake.operators.snowflake import SnowflakeOperator

import requests
import json
import boto3
import logging
import traceback

logger = logging.getLogger(__name__)

default_args = {
    "owner": "jatin",
    "retries": 1,
    "retry_delay": timedelta(minutes=2)
}


def extract_and_push_to_s3():
    try:
        logger.info("Starting weather extraction pipeline...")

        # Fetch weather data
        API_KEY = Variable.get("OPENWEATHER_API_KEY")
        API_URL = f"https://api.openweathermap.org/data/2.5/weather?q=Sydney&appid={API_KEY}"

        logger.info("Fetching weather data from OpenWeather API...")

        response = requests.get(API_URL)
        response.raise_for_status()

        data = response.json()

        logger.info("Weather data received successfully.")

        # Create timestamped filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"weather_{timestamp}.json"

        # Get AWS credentials from Airflow Connection
        aws_conn = BaseHook.get_connection("aws_default")

        s3_client = boto3.client(
            "s3",
            aws_access_key_id=aws_conn.login,
            aws_secret_access_key=aws_conn.password,
            region_name=aws_conn.extra_dejson.get("region_name")
        )

        logger.info(f"Uploading {filename} to S3 bucket...")

        # Upload JSON to S3
        s3_client.put_object(
            Bucket="sanket-batch-ingestion-bucket",
            Key=filename,
            Body=json.dumps(data)
        )

        logger.info(f"{filename} uploaded successfully to S3.")
        logger.info("Weather extraction task completed successfully.")

    except requests.exceptions.RequestException as e:
        logger.error(f"API Error: {e}")
        raise

    except boto3.exceptions.Boto3Error as e:
        logger.error(f"AWS Error: {e}")
        raise

    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        logger.error(traceback.format_exc())
        raise


with DAG(
    dag_id="api_to_s3_pipeline",
    default_args=default_args,
    start_date=datetime(2026, 6, 28),
    schedule="@daily",
    catchup=False,
    tags=["weather", "aws", "s3"]
) as dag:

    execute_pipeline = PythonOperator(
        task_id="run_extraction_and_upload",
        python_callable=extract_and_push_to_s3
    )

    load_to_snowflake = SnowflakeOperator(
        task_id="copy_s3_to_snowflake",
        snowflake_conn_id="snowflake_conn",
        sql="""
        COPY INTO raw_api_data (json_payload)
        FROM @my_s3_stage
        FILE_FORMAT = (TYPE = JSON);
        """
    )

    execute_pipeline >> load_to_snowflake