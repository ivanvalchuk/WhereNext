import dlt
import pandas as pd

from pathlib import Path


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
        dataset_name=dataset_name
    )

    return pipeline


def load_dataframe(
        pipeline: dlt.Pipeline,
        df: pd.DataFrame,
        table_name: str,
        write_disposition: str = "replace",
):
    """
    Load DataFrame into DuckDB.
    """

    # load DataFrame into DuckDB.
    load_info = pipeline.run(
        df,
        table_name=table_name,
        write_disposition=write_disposition,
    )

    return load_info


def load_csv(
    pipeline: dlt.Pipeline,
    csv_path: Path,
    table_name: str,
    write_disposition: str = "replace",
):
    """
    Read CSV and load it into DuckDB.
    """

    # read CSV into DataFrame
    df = pd.read_csv(csv_path)

    # reuse generic DataFrame loader
    return load_dataframe(
        pipeline=pipeline,
        df=df,
        table_name=table_name,
        write_disposition=write_disposition,
    )