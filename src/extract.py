import pandas as pd

from src.config.paths import RAW_DIR


def extract_customers() -> pd.DataFrame: 
    """
    Read raw customers CSV.
    """

    csv_path = RAW_DIR / "raw_customers.csv"

    # ensure raw directory exists
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    return pd.read_csv(csv_path)