from src.config.paths import RAW_DIR, WAREHOUSE_DIR
from src.utils.duckdb_loader import create_pipeline, load_csv


db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"
csv_path = RAW_DIR / "raw_customers.csv"

def load():

    print("Started loading raw data")

    pipeline = create_pipeline(
        db_path=db_path,
        dataset_name="raw_data")

    load_csv(
        pipeline=pipeline,
        csv_path=csv_path,
        table_name="customers",
    )

    print("Loading completed successfully")


if __name__ == "__main__":
    load()