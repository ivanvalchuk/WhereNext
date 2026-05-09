import duckdb

from src.config.paths import WAREHOUSE_DIR

db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"

def get_connection() -> duckdb.DuckDBPyConnection:
    return duckdb.connect(db_path)