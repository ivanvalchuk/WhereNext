import pytest
import re
import pandas as pd

from src.config.paths import TRANSFORMED_DIR

csv_path = TRANSFORMED_DIR / "staged_customers.csv"

@pytest.fixture
def df():
    return pd.read_csv(csv_path)

def test_row_count(df):
    assert len(df) == 3102
    
def test_columns(df):
    assert list(df.columns) == ["id", "first_name", "last_name"]

def test_no_nulls(df):
    assert df.isnull().sum().sum() == 0

def test_unique_ids(df):
    assert df["id"].is_unique

def test_id_format(df):
    pattern = re.compile(r'^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$')
    assert df["id"].apply(lambda x: isinstance(x, str) and bool(pattern.match(x))).all()

def test_name_split(df):
    assert df["first_name"].str.strip().ne("").all()
    assert df["last_name"].str.strip().ne("").all()

def test_titles_removed(df):
    forbidden = r"(?:Dr\.|Miss|Mr\.|Mrs\.|Ms\.|MD|PhD|DDS|DVM|Jr\.|II|III)"
    assert ~df["first_name"].str.contains(forbidden, case=False, regex=True).any()
    assert ~df["last_name"].str.contains(forbidden, case=False, regex=True).any()

def test_no_duplicate_ids(df):
    assert df.duplicated(subset=["id"]).sum() == 0

def test_split_logic(df):
    assert (df["first_name"].str.split().str.len() == 1).all() 
    assert (df["last_name"].str.split().str.len() >= 1).all()