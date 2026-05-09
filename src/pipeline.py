from src.extract import extract_customers
from src.load import (
    load_raw_customers, 
    load_transformed_customers,
)

from src.transform import transform_customers

from src.validators import (
    validate_row_count, 
    validate_no_nulls,
    validate_unique_ids,
    validate_uuid_id_column_format,
    validate_required_columns,
    validate_first_name_values,
    validate_titles_removed,
    validate_split_logic,
) 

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
    validate_row_count(transformed_df, expected_count=3102)
    validate_no_nulls(transformed_df)
    validate_unique_ids(transformed_df)
    validate_uuid_id_column_format(transformed_df)

    validate_required_columns(transformed_df)
    validate_first_name_values(transformed_df)
    validate_titles_removed(transformed_df)
    validate_split_logic(transformed_df)

    print("Data validation completed successfully \n")

    # load transformed layer
    load_transformed_customers(transformed_df)

    print("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()