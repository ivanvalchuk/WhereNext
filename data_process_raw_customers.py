
import pandas as pd

df = pd.read_csv("raw_customers.csv")

df["clean_name"] = df["name"].str.replace(r"^(Dr\.|Miss|Mr\.|Mrs\.|Ms\.)\s+", "", regex=True)
df["clean_name"] = df["clean_name"].str.replace(r"\s+(MD|PhD|DDS|DVM|Jr\.|II|III)$", "", regex=True)
df[["first_name", "last_name"]] = df["clean_name"].str.split(expand=True)
df[["id", "first_name", "last_name"]]
