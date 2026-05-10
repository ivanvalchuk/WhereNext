from src.config.db import STG_CUSTOMERS_TABLE
# ------------------------------------------------------------------------------------------------------------------------------------------
# Database validators
# ------------------------------------------------------------------------------------------------------------------------------------------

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
    UUID_REGEX = (
        r"^[a-f0-9]{8}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{12}$"
    )
    result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE id !~ '{UUID_REGEX}'
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Invalid UUID format detected in the database"
        )

def validate_db_titles_removed(con) -> None:
    title_regex = (
        r"(Dr\.|Miss|Mr\.|Mrs\.|Ms\.|MD|PhD|DDS|DVM|Jr\.|II|III)"
    )
    result = con.execute(f"""
        SELECT COUNT(*)
        FROM {STG_CUSTOMERS_TABLE}
        WHERE
            first_name ~ ?
            OR
            last_name ~ ?
    """,
    [title_regex, title_regex]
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



