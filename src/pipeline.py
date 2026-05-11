from src.extract import extract_customers
from src.config.db import get_connection
from src.load import (
    load_raw_customers, 
    load_transformed_customers,
)
from src.utils.duckdb_loader import create_pipeline
from src.config.db import DB_PATH

from src.transform import transform_customers

import src.df_validators as df_validators
import src.db_validators as db_validators

def run_pipeline() -> None:

    print("Starting pipeline...")

    pipeline = create_pipeline(
        db_path=DB_PATH,
        dataset_name="main",
    )

     # extract raw source data
    raw_df = extract_customers()
    
    con = get_connection()

    try:
        # verify raw_table not already loaded
        db_validators.validate_raw_table_not_already_loaded(
            con=con, 
            source_df=raw_df
        )

        # load raw layer
        load_raw_customers(pipeline=pipeline,
                        raw_df=raw_df)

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
        load_transformed_customers(pipeline=pipeline,
                                transformed_df=transformed_df)

        # validate DB data
        print("Starting DB data validation...")

        db_validators.validate_db_row_count(con=con, expected_count=3102)
        db_validators.validate_db_no_null(con)
        db_validators.validate_db_unique_ids(con)
        db_validators.validate_db_uuid_id_column(con)
        db_validators.validate_db_titles_removed(con)
        db_validators.validate_db_split_logic(con)


        print("DB data validation completed successfully \n")

        print("Pipeline completed successfully")

    finally:
        con.close()

if __name__ == "__main__":
    run_pipeline()