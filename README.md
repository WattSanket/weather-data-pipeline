# Weather Data Pipeline using Apache Airflow, AWS S3 & Snowflake

![Python](https://img.shields.io/badge/Python-3.8-blue?logo=python)
![Apache Airflow](https://img.shields.io/badge/Apache-Airflow-red?logo=apache-airflow)
![AWS S3](https://img.shields.io/badge/AWS-S3-orange?logo=amazon-aws)
![Snowflake](https://img.shields.io/badge/Snowflake-Data%20Warehouse-blue?logo=snowflake)
![Docker](https://img.shields.io/badge/Docker-Container-blue?logo=docker)

## Overview

This project demonstrates an end-to-end batch data pipeline that extracts weather data from the OpenWeather API, stores it in Amazon S3, and loads it into Snowflake using Apache Airflow for orchestration.

The project follows data engineering best practices such as workflow automation, secure credential management, structured logging, and warehouse layering.

---

## Architecture

![Architecture](architecture/pipeline_architecture.png)

---

## Tech Stack

* Python
* Apache Airflow
* Docker
* AWS S3
* Snowflake
* SQL
* Boto3
* Requests

---

## Features

* Automated weather data extraction
* Airflow DAG orchestration
* Upload JSON files to Amazon S3
* Automatic Snowflake ingestion using COPY INTO
* Secure credentials using Airflow Connections and Variables
* Structured logging
* Error handling
* Batch processing architecture

---

## Project Structure

```text
weather-data-pipeline/
│
├── airflow/
│   └── dags/
│       └── api_to_s3_dag.py
│
├── sql/
│   ├── 001_Database_schema.sql
│   ├── 002_storage_integration.sql
│   ├── 003_file_format.sql
│   ├── 004_raw_data.sql
│   └── 005_Curated_table.sql
│
├── data/
├── notebooks/
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Setup

### Clone the repository

```bash
git clone https://github.com/WattSanket/weather-data-pipeline.git
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Start Airflow

```bash
docker compose up
```

### Trigger DAG

Open

http://localhost:8080

and trigger

api_to_s3_pipeline

---

## SQL Scripts

| File                          | Purpose                                                                                   |
| ----------------------------- | ----------------------------------------------------------------------------------------- |
| `001_Database_schema.sql`     | Creates the Snowflake database, schema, warehouse, and required objects.                  |
| `002_storage_integration.sql` | Configures the AWS S3 Storage Integration and IAM trust relationship.                     |
| `003_file_format.sql`         | Creates the JSON file format and external stage for S3 ingestion.                         |
| `004_raw_data.sql`            | Creates the raw (Bronze) table used to ingest JSON data from S3.                          |
| `005_Curated_table.sql`       | Creates the curated (Silver) table/view by transforming and flattening the raw JSON data. |


---

## Pipeline Workflow

1. Fetch weather data from OpenWeather API
2. Upload JSON file to Amazon S3
3. Airflow triggers Snowflake COPY INTO command
4. Data lands in the Raw (Bronze) layer
5. SQL transformations create the Curated (Silver) layer

---

## Screenshots

### Airflow DAG

![Airflow](screenshots/airflow_graph.png)

### Airflow Logs

![Airflow](screenshots/airflow_logs.png)

### Snowflake

![Snowflake](screenshots/snowflake_data.png)

### Amazon S3

![S3](screenshots/s3_bucket.png)

---

## Key Learnings

- Building production-style Airflow DAGs
- Secure credential management using Airflow Connections and Variables
- Integrating AWS S3 with Snowflake
- Implementing Snowflake Storage Integrations
- Designing Bronze and Silver data layers
- Logging and exception handling in Airflow
- Building an end-to-end batch ingestion pipeline

---

## Future Improvements

* Kafka streaming pipeline
* dbt transformations
* Great Expectations data quality checks
* CI/CD using GitHub Actions
* Infrastructure as Code with Terraform
* Monitoring and alerting

---

## Author

**Sanket Watt**

Software Engineer | Data Engineering Enthusiast
