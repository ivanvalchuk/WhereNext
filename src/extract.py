import pandas as pd

from src.config.paths import RAW_DIR

csv_path = RAW_DIR / "raw_customers.csv"

# ensure folders exists
csv_path.parent.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(csv_path)
df = df.copy()