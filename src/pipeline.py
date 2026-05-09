from src.extract import extract_customers
from src.warehouse import get_connection
from src.load import (
    load_raw_customers, 
    load_transformed_customers,
)

from src.transform import transform_customers

import src.df_validators as df_validators
import src.db_validators as db_validators

def run_pipeline() -> None:

    print("Starting pipeline...")

     # extract raw source data
    raw_df = extract_customers()
    
    # load raw layer
    load_raw_customers(raw_df)

    # transform data
    transformed_df = transform_customers(raw_df)

    # validate transformed data
    print("Starting transformed data validation...")
    df_validators.validate_df_row_count(transformed_df, expected_count=3102)
    df_validators.validate_df_no_nulls(transformed_df)
    df_validators.validate_df_unique_ids(transformed_df)
    df_validators.validate_df_uuid_id_column(transformed_df)

    df_validators.validate_df_required_columns(transformed_df)
    df_validators.validate_df_first_name_values(transformed_df)
    df_validators.validate_df_titles_removed(transformed_df)
    df_validators.validate_df_split_logic(transformed_df)

    print("Data validation completed successfully \n")

    # load transformed layer
    load_transformed_customers(transformed_df)

    # validate transformed data
    print("Starting DB data validation...")

    con = get_connection()
    db_validators.validate_db_row_count(con=con, expected_count=3102)
    db_validators.validate_db_no_null(con)
    db_validators.validate_db_unique_ids(con)
    db_validators.validate_db_uuid_id_column(con)
    db_validators.validate_db_titles_removed(con)
    db_validators.validate_db_split_logic(con)


    print("DB data validation completed successfully \n")

    print("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()