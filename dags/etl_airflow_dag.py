"""
Roche Coding Session - Airflow DAG
"""
from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator
from scripts.etl_airflow_task import extract_transform, load_to_sqlite

default_args = {"owner": "arun.kumar", "start_date": datetime(2025, 10, 28), "retries": 0}

with DAG(
    dag_id="roche_etl_airflow",
    default_args=default_args,
    schedule_interval=None,
    catchup=False,
    description="Roche ETL pipeline orchestrated with Airflow",
) as dag:
    extract_transform_task = PythonOperator(
        task_id="extract_transform",
        python_callable=extract_transform,
    )
    load_task = PythonOperator(
        task_id="load_to_sqlite",
        python_callable=load_to_sqlite,
    )
    extract_transform_task >> load_task
