from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

from src.transform import transform
from src.load import load

import subprocess

def run_test_transform():
    result = subprocess.run(
        ["pytest", "tests/test_transform.py", "-v"], 
        capture_output=True, 
        text=True)
    
    print(result.stdout)
    print(result.stderr)

    if result.returncode != 0:
        raise Exception("Tests failed")

def run_test_load():
    result = subprocess.run(
        ["pytest", "tests/test_load.py", "-v"], 
        capture_output=True, 
        text=True)
    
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

    transform_task = PythonOperator(
        task_id = "transform_customers",
        python_callable=transform
    )

    test_transform_task = PythonOperator(
    task_id = "test_transform",
    python_callable=transform
    )
      
    load_task = PythonOperator(
        task_id="load_customers",
        python_callable=load
    )

    test_load_task = PythonOperator(
        task_id="test_load_customers",
        python_callable=run_test_load
    )

transform_task >> test_transform_task >> load_task >> test_load_task
