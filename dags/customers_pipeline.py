from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

from src.load_pipeline import run_pipeline

import subprocess

def run_tests():
    result = subprocess.run(["pytest", "tests", "-v"], capture_output=True, text=True)
    print(result.stdout)
    print(result.stderr)

    if result.returncode != 0:
        raise Exception("Tests failed")

with DAG(
    dag_id="customers_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["customers"]
) as dag:

    run_pipeline_task = PythonOperator(
        task_id="run_pipeline",
        python_callable=run_pipeline
    )

    test_task = PythonOperator(
        task_id = "run_tests",
        python_callable=run_tests
    )

    run_pipeline_task >> test_task