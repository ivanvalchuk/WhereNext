import dlt
import pandas as pd

from src.transform import transform_customers

def run_pipeline():
    print("Running customers_pipeline")

    df = pd.read_csv("data/raw_customers.csv")
    df = transform_customers(df)

    pipeline = dlt.pipeline(
        pipeline_name="customers_pipeline",
        destination="duckdb",
        dataset_name="raw_data"
    )
    
    pipeline.run(df, table_name="customers")

if __name__ == "__main__":
    run_pipeline()