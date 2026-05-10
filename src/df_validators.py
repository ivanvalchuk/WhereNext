import re
import pandas as pd


# ------------------------------------------------------------------------------------------------------------------------------------------
# DataFrame validators
# ------------------------------------------------------------------------------------------------------------------------------------------

def validate_df_row_count(
        df: pd.DataFrame,
        expected_count: int) -> None:
    if len(df) != expected_count:
        raise ValueError(
            f"Expected {expected_count} rows, "
            f"got {len(df)}"
        )

def validate_df_no_nulls(df: pd.DataFrame) -> None:
    if df.isnull().sum().sum() > 0:
        raise ValueError(
            "Data contains null values"
        )


def validate_df_unique_ids(df: pd.DataFrame) -> None:
    if not df["id"].is_unique:
        raise ValueError(
            "Duplicate IDs detected"
        )


def validate_df_uuid_id_column(df: pd.DataFrame) -> None:
    pattern = re.compile(
        r"^[a-f0-9]{8}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{4}-"
        r"[a-f0-9]{12}$"
    )

    if not df["id"].apply(
             lambda x: isinstance(x, str)
        and bool(pattern.match(x))
    ).all():
        raise ValueError(
            "Invalid UUID format detected"
        )
    

def validate_df_required_columns(df: pd.DataFrame) -> None:
    expected_columns = [
        "id", 
        "first_name", 
        "last_name"
    ]

    if list(df.columns) != expected_columns:
        raise ValueError(
            f"Expected columns: {expected_columns}"
        )
    

def validate_df_first_name_values(df: pd.DataFrame) -> None:
    
    valid = (
        df["first_name"] \
        .str.strip() \
        .ne("") \
        .all()
    )

    if not valid:
        raise ValueError(
                "Empty first name values detected"
            )
    

def validate_df_titles_removed(df: pd.DataFrame):
    forbidden = ( 
        r"(?:Dr\.|Miss|Mr\.|Mrs\.|Ms\."
        r"|MD|PhD|DDS|DVM|Jr\.|II|III)"
    )

    if df["first_name"].str.contains(
        forbidden,
        case=False,
        regex=True
    ).any():
        
        raise ValueError(
            "Titles detected in first_name"
        )
    if df["last_name"].str.contains(
        forbidden,
        case=False,
        regex=True
    ).any():
        
        raise ValueError(
            "Titles detected in last_name"
        )
    

def validate_df_split_logic(df: pd.DataFrame) -> None:
    
    valid_first_name = (
        df["first_name"]
        .str.split()
        .str.len()
        == 1
    ).all()

    if not valid_first_name:
        raise ValueError(
            "Invalid first_name split logic"
        )
    
    valid_last_name = (
        df["last_name"]
        .str.split()
        .str.len()
        >= 1
    ).all()

    if not valid_last_name:
        raise ValueError(
            "Invalid last_name split logic"
        )
