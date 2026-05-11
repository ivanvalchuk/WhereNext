import dlt
import pandas as pd

from pathlib import Path
from src.config.db import get_connection


def create_pipeline(
        db_path: Path,
        dataset_name: str,
        ) -> dlt.Pipeline:
    """
    Create and return a dlt DuckDB pipeline.
    """

    # create warehouse directory if needed
    db_path.parent.mkdir(parents=True, exist_ok=True)
    
    # configure dlt pipeline
    pipeline = dlt.pipeline(
        pipeline_name="customers_pipeline",
        destination=dlt.destinations.duckdb(
            credentials={"database": str(db_path)}
        ),
        dataset_name=dataset_name,
    )

    return pipeline


def load_dataframe(
        pipeline: dlt.Pipeline,
        df: pd.DataFrame,
        table_name: str,
        write_disposition: str = "append",
):
    con = get_connection()
    try:
        tables = con.execute("""
            SHOW TABLES
        """).df()
        if table_name in tables["name"].values:
            write_disposition = "replace"
        else:
            write_disposition = "append"
    
    finally:
        con.close()

    # load DataFrame into DuckDB.
    load_info = pipeline.run(
        df,
        table_name=table_name,
        write_disposition=write_disposition,
    )

    return load_info