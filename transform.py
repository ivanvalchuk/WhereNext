import pandas as pd
import re

def transform_customers(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()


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

    return df[["id", "first_name", "last_name"]]