import pandas as pd
import re

from src.config.paths import DATA_DIR

csv_path = DATA_DIR / "raw_customers.csv"

def transform():

    print("Started transformation...")

    # ensure folders exists
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(csv_path)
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

    transformed_df = df[["id", "first_name", "last_name"]]
    transformed_df.to_csv(DATA_DIR / "staged_customers.csv", index=False)

    print("Transformation completed successfully")

if __name__ == "__main__":
    transform()