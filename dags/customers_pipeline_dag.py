from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

from src.load_pipeline import run_pipeline

with DAG(
    dag_id="customers_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["customers"]
) as dag:

    run_pipeline_task = PythonOperator(
        task_id="run_pipeline",
        python_callable=run_customers_pipeline,
    )