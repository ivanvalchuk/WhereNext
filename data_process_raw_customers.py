import dlt
import pandas as pd
import re

df = pd.read_csv("raw_customers.csv")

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

df = df[["id", "first_name", "last_name"]]

pipeline = dlt.pipeline(
    pipeline_name="customers_pipeline",
    destination="duckdb",
    dataset_name="raw_data"
)

pipeline.run(df, table_name="customers")
