import pandas as pd
from dlt.pipeline import Pipeline
from src.utils.duckdb_loader import load_dataframe
from src.config.db import (
    RAW_CUSTOMERS_TABLE, STG_CUSTOMERS_TABLE,
    get_connection
)

def load_raw_customers(
        pipeline: Pipeline, 
        raw_df: pd.DataFrame
        ) -> None:

    print("Started loading raw data")

    con = get_connection()

    try:
        tables = con.execute("""
            SHOW TABLES
        """).df()

        if RAW_CUSTOMERS_TABLE in tables["name"].values:
            write_disposition = "replace"
        else:
            write_disposition = "append"
    finally:
        con.close()

    load_dataframe(
        pipeline=pipeline,
        df=raw_df,
        table_name=RAW_CUSTOMERS_TABLE,
        write_disposition=write_disposition,
    )

    print("Loading completed successfully \n")


def load_transformed_customers(
        pipeline: Pipeline,
        transformed_df: pd.DataFrame,
        write_disposition: str = "append"
        ) -> None:

    print("Started loading transformed data")

    load_dataframe(
        pipeline=pipeline,
        df=transformed_df,
        table_name=STG_CUSTOMERS_TABLE,
        write_disposition=write_disposition,
    )

    print("Loading completed successfully \n")
