import dlt
import pandas as pd
from transform import transform_customers

df = pd.read_csv("raw_customers.csv")
df = transform_customers(df)

pipeline = dlt.pipeline(
    pipeline_name="customers_pipeline",
    destination="duckdb",
    dataset_name="raw_data"
)

pipeline.run(df, table_name="customers")
