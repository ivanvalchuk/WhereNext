import pandas as pd
from src.config.paths import RAW_DIR, WAREHOUSE_DIR
from src.utils.duckdb_loader import create_pipeline, load_dataframe

from src.transform import transform_customers

db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"

def load_raw_customers(raw_df: pd.DataFrame) -> None:

    print("Started loading raw data")

    pipeline = create_pipeline(
        db_path=db_path,
        dataset_name="raw_data")

    load_dataframe(
        pipeline=pipeline,
        df=raw_df,
        table_name="customers",
    )

    print("Loading completed successfully \n")


def load_transformed_customers(transformed_df: pd.DataFrame):

    print("Started loading transformed data")

    pipeline = create_pipeline(
        db_path=db_path,
        dataset_name="stg_data")

    load_dataframe(
        pipeline=pipeline,
        df=transformed_df,
        table_name="customers",
    )

    print("Loading completed successfully \n")


if __name__ == "__main__":
    transform_customers()