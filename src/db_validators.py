

# ------------------------------------------------------------------------------------------------------------------------------------------
# Database validators
# ------------------------------------------------------------------------------------------------------------------------------------------

def validate_db_row_count(
        con,
        expected_count: int
) -> None:
    result = con.execute("""
        SELECT COUNT(*) 
        FROM stg_data.customers
    """).fetchone()[0]

    if result != expected_count:
        raise ValueError(
            f"Unexpected row count: {result}"
        )


def validate_db_no_null(con) -> None:
    result = con.execute("""
        SELECT COUNT(*)
        FROM stg_data.customers
        WHERE id IS NULL
            OR first_name IS NULL
            OR last_name IS NULL
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "NULL values detected in database"
        )


def validate_db_unique_ids(con) -> None:
    result = con.execute("""
        SELECT COUNT(*) - COUNT(DISTINCT id)
        FROM stg_data.customers
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Duplicate IDs detected in database"
        )

def validate_db_uuid_id_column(con) -> None:
    result = con.execute("""
        SELECT COUNT(*)
        FROM stg_data.customers
        WHERE id !~
            '^[a-f0-9]{8}-'
            '[a-f0-9]{4}-'
            '[a-f0-9]{4}-'
            '[a-f0-9]{4}-'
            '[a-f0-9]{12}$'
    """).fetchone()[0]

    if result > 0:
        raise ValueError(
            "Invalid UUID format detected in the database"
        )

def validate_db_titles_removed(con) -> None:
    result = con.execute("""
        SELECT COUNT(*)
        FROM stg_data.customers
        WHERE
            first_name ~
                '(Dr\.|Miss|Mr\.|Mrs\.|Ms\.|MD|PhD|DDS|DVM|Jr\.|II|III)'
            OR
            last_name ~
                '(Dr\.|Miss|Mr\.|Mrs\.|Ms\.|MD|PhD|DDS|DVM|Jr\.|II|III)'
    """).fetchone()[0]
    if result > 0:
        raise ValueError(
            "Titles detected in database"
        )


def validate_db_split_logic(con) -> None:
     result = con.execute("""
        SELECT COUNT(*)
        FROM stg_data.customers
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



