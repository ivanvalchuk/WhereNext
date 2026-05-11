import pandas as pd
from dlt.pipeline import Pipeline
from src.utils.duckdb_loader import load_dataframe
from src.config.db import RAW_CUSTOMERS_TABLE, STG_CUSTOMERS_TABLE

def load_raw_customers(pipeline: Pipeline, 
                       raw_df: pd.DataFrame
                       ) -> None:

    print("Started loading raw data")

    load_dataframe(
        pipeline=pipeline,
        df=raw_df,
        table_name=RAW_CUSTOMERS_TABLE,
    )

    print("Loading completed successfully \n")


def load_transformed_customers(pipeline: Pipeline,
                               transformed_df: pd.DataFrame
                               ) -> None:

    print("Started loading transformed data")

    load_dataframe(
        pipeline=pipeline,
        df=transformed_df,
        table_name=STG_CUSTOMERS_TABLE,
    )

    print("Loading completed successfully \n")
