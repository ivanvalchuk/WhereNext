import pandas as pd
from src.config.db import DB_PATH
from src.utils.duckdb_loader import create_pipeline, load_dataframe

from src.transform import transform_customers

def load_raw_customers(raw_df: pd.DataFrame) -> None:

    print("Started loading raw data")

    pipeline = create_pipeline(
        db_path=DB_PATH,
        dataset_name="main")

    load_dataframe(
        pipeline=pipeline,
        df=raw_df,
        table_name="raw_customers",
    )

    print("Loading completed successfully \n")


def load_transformed_customers(transformed_df: pd.DataFrame):

    print("Started loading transformed data")

    pipeline = create_pipeline(
        db_path=DB_PATH,
        dataset_name="main")

    load_dataframe(
        pipeline=pipeline,
        df=transformed_df,
        table_name="stg_customers",
    )

    print("Loading completed successfully \n")


if __name__ == "__main__":
    transform_customers()