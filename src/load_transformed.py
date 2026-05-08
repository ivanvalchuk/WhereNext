from src.config.paths import RAW_DIR, WAREHOUSE_DIR
from src.utils.duckdb_loader import create_pipeline, load_dataframe

from src.transform import transform


db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"

def load():

    print("Started loading transformed data")

    transformed_df = transform()

    pipeline = create_pipeline(
        db_path=db_path,
        dataset_name="raw_data")

    load_dataframe(
        pipeline=pipeline,
        df=transformed_df,
        table_name="transformed_customers",
    )

    print("Loading completed successfully")


if __name__ == "__main__":
    load()