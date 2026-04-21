# =========================
# README.md
# =========================
# ETL Pipeline with Airflow

## Features
- CSV + API Data Extraction
- Data Transformation using Pandas
- Load into MySQL
- Automated scheduling using Airflow

## Run Airflow
1. Install Airflow
2. Initialize DB:
   airflow db init
3. Start services:
   airflow webserver
   airflow scheduler

## Run ETL DAG
Trigger DAG from Airflow UI
