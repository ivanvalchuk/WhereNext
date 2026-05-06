import dlt
import pandas as pd
import logging

from src.config.paths import DATA_DIR 
from src.transform import transform_customers


db_path = DATA_DIR / "customers_pipeline.duckdb"
csv_path = DATA_DIR / "raw_customers.csv"

def run_pipeline():

    print("Running customers_pipeline")

    # ensure folders exists
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)
    df = transform_customers(df)

    pipeline = dlt.pipeline(
        pipeline_name="customers_pipeline",
        destination=dlt.destinations.duckdb(
            credentials={"database": str(db_path)}
        ),
        dataset_name="raw_data",
    )
    
    load_info = pipeline.run(
        df, 
        table_name="customers",
        write_disposition="replace"
    )

    print("Pipeline completed successfully")
    print(str(load_info))

if __name__ == "__main__":
    run_pipeline()