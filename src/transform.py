import re
from src.config.paths import RAW_DIR, WAREHOUSE_DIR

from src.extract import df


db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"
csv_path = RAW_DIR / "raw_customers.csv"

def transform():

    print("Started transformation...")


    df["clean_name"] = df["name"].str.replace(
        r"^(Dr\.|Miss|Mr\.|Mrs\.|Ms\.)\s+",
        "", 
        flags=re.IGNORECASE, 
        regex=True
    )

    df["clean_name"] = df["clean_name"].str.replace(
        r"\s+(MD|PhD|DDS|DVM|Jr\.|II|III)$", 
        "", 
        flags=re.IGNORECASE, 
        regex=True
    )

    df[["first_name", "last_name"]] = df["clean_name"].str.split(expand=True)

    transformed_df = df[["id", "first_name", "last_name"]]

    print("Transformation completed successfully")
    return transformed_df

if __name__ == "__main__":
    transform()