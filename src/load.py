import dlt
import pandas as pd

from src.config.paths import TRANSFORMED_DIR, WAREHOUSE_DIR 

csv_path = TRANSFORMED_DIR / "staged_customers.csv"
db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"


def load():

    print("Started loading...")

    # ensure folders exists
    db_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)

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

    print("Loading completed successfully")


if __name__ == "__main__":
    load()