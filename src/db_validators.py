import pandas as pd

from src.config.db import RAW_CUSTOMERS_TABLE, STG_CUSTOMERS_TABLE
from src.config.patterns import UUID_REGEX, TITLES_REGEX
# ------------------------------------------------------------------------------------------------------------------------------------------
# Database validators
# ------------------------------------------------------------------------------------------------------------------------------------------

def validate_raw_table_not_already_loaded(
        con,
        source_df: pd.DataFrame
        ) -> None:
    tables = con.execute("""
        SHOW TABLES
    """).df()

    # First run - table doesn't exist yet
    if RAW_CUSTOMERS_TABLE in tables["name"].values:

        db_df = con.sql(f"""
            SELECT *
            FROM {RAW_CUSTOMERS_TABLE}
            """).df()
    
        if db_df.equals(source_df):
            raise ValueError(
                f"Source dataframe already exists in {RAW_CUSTOMERS_TABLE}"
            )

def validate_db_row_count(
        con,
        expected_count: int
        ) -> None:
    
    result = con.execute(f"""
        SELECT COUNT(*) 
        FROM {STG_CUSTOMERS_TABLE}
    """).fetchone()[0]

    if result != expected_count:
        raise ValueError(
            f"Unexpected row count: {result}"
        )

def validate_db_no_null(con) -> None:
    result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE id IS NULL
            OR first_name IS NULL
            OR last_name IS NULL
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "NULL values detected in database"
        )

def validate_db_unique_ids(con) -> None:
    result = con.execute(f"""
        SELECT COUNT(*) - COUNT(DISTINCT id)
        FROM {STG_CUSTOMERS_TABLE}
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Duplicate IDs detected in database"
        )

def validate_db_uuid_id_column(con) -> None:

    result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE id !~ ?
    """,
    [UUID_REGEX]
    ).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Invalid UUID format detected in the database"
        )

def validate_db_titles_removed(con) -> None:
    result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE
            first_name ~ ?
            OR
            last_name ~ ?
    """,
    [TITLES_REGEX, TITLES_REGEX]
    ).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Titles detected in database"
        )

def validate_db_split_logic(con) -> None:
     result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE 
            array_length(
                string_split(first_name, ' ')
            ) > 1
            OR 
            array_length(
                string_split(last_name, ' ')
            ) > 1
    """).fetchone()[0]
     
     if result > 0:
        raise ValueError(
            "Invalid split logic detected in database"
        )
     