from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime

from src.transform import transform
from src.load import load
from src.utils.testing import run_pytest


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
        python_callable=run_pytest,
        op_kwargs={"file": "tests/test_transform.py"}
    )
      
    load_task = PythonOperator(
        task_id="load_customers",
        python_callable=load
    )

    test_load_task = PythonOperator(
        task_id="test_load_customers",
        python_callable=run_pytest,
        op_kwargs={"file": "tests/test_load.py"}
    )

transform_task >> test_transform_task >> load_task >> test_load_task
