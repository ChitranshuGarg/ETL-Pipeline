# =========================
# dags/etl_dag.py
# =========================
from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# Add project path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from main import run_etl


def run_csv():
    run_etl("csv")


def run_api():
    run_etl("api")


default_args = {
    'owner': 'airflow',
    'start_date': datetime(2024, 1, 1),
}

with DAG(
    dag_id='etl_pipeline_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    csv_task = PythonOperator(
        task_id='run_csv_etl',
        python_callable=run_csv
    )

    api_task = PythonOperator(
        task_id='run_api_etl',
        python_callable=run_api
    )

    csv_task >> api_task
