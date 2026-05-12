import re
import pandas as pd
from src.config.patterns import UUID_REGEX, TITLES_REGEX


# ------------------------------------------------------------------------------------------------------------------------------------------
# DataFrame validators
# ------------------------------------------------------------------------------------------------------------------------------------------

def validate_df_no_nulls(df: pd.DataFrame) -> None:
    if df.isnull().sum().sum() > 0:
        raise ValueError(
            "Data contains null values"
        )


def validate_df_unique_ids(df: pd.DataFrame) -> None:
    duplicate_ids = df.loc[
        df["id"].duplicated(),
        "id"
    ].to_list()

    if duplicate_ids:
        raise ValueError(
            f"Duplicate IDs detected: {duplicate_ids}"
        )


def validate_df_uuid_id_column(df: pd.DataFrame) -> None:
    pattern = re.compile(UUID_REGEX)

    valid_mask = df["id"].apply(
        lambda x: isinstance(x, str)
        and bool(pattern.match(x))
    )

    if not valid_mask.all():
        invalid_ids = df.loc[
            ~valid_mask,
            "id"
        ].to_list()

        raise ValueError(
            f"Invalid UUID format detected: {invalid_ids}"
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

    if df["first_name"].str.contains(
        TITLES_REGEX,
        case=False,
        regex=True,
        na=False,
    ).any():
        
        raise ValueError(
            "Titles detected in first_name"
        )
    
    if df["last_name"].str.contains(
        TITLES_REGEX,
        case=False,
        regex=True,
        na=False,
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
