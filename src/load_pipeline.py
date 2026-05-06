import dlt
import pandas as pd
from pathlib import Path

from src.transform import transform_customers

BASE_DIR = Path(__file__).resolve().parents[1]
db_path = BASE_DIR / "data" / "customers_pipeline.duckdb"

def run_pipeline():
    print("Running customers_pipeline")

    df = pd.read_csv(BASE_DIR / "data" / "raw_customers.csv")
    df = transform_customers(df)
    
    # ensure folder exists
    db_path.parent.mkdir(parents=True, exist_ok=True)

    pipeline = dlt.pipeline(
        pipeline_name="customers_pipeline",
        destination=dlt.destinations.duckdb(
            credentials={"database": str(db_path)}
        ),
        dataset_name="raw_data",
    )
    
    pipeline.run(df, table_name="customers")

if __name__ == "__main__":
    run_pipeline()