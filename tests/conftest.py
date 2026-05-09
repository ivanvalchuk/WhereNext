import pytest
import pandas as pd

from src.extract import extract_customers
from src.transform import transform_customers


@pytest.fixture
def customers_df() -> pd.DataFrame:

    raw_df = extract_customers()
    transformed_df = transform_customers(raw_df)
    
    return transformed_df