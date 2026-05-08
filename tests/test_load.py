import pytest
import duckdb

from src.config.paths import WAREHOUSE_DIR


db_path = WAREHOUSE_DIR / "customers_pipeline.duckdb"

@pytest.fixture
def con():
    conn = duckdb.connect(db_path)
    yield conn
    conn.close

def test_row_count(con):
    result = con.execute("""
        SELECT COUNT(*) FROM raw_data.customers
    """).fetchone()[0]

    assert result == 3102

def test_no_nulls(con):
    result = con.execute("""
            SELECT COUNT(*)
            FROM raw_data.customers
            WHERE id IS NULL
                OR first_name IS NULL
                OR last_name IS NULL
    """).fetchone()[0]

    assert result == 0

def test_unique_ids(con):
    result = con.execute("""
        SELECT COUNT(*) - COUNT(DISTINCT id)
        FROM raw_data.customers
    """).fetchone()[0]

    assert result == 0

def test_id_format(con):
    result = con.execute("""
        SELECT COUNT(*)
        FROM raw_data.customers
        WHERE id !~ '^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$'
        """)

def test_no_duplicate_ids(con):
    result = con.execute("""
        SELECT COUNT(*)
        FROM (
            SELECT id
            FROM raw_data.customers
            GROUP BY id
            HAVING COUNT(*) > 1
            )
        """).fetchone()[0]
    assert result == 0

def test_split_logic(con):
    result = con.execute("""
        SELECT COUNT(*)
        FROM raw_data.customers
        WHERE 
            array_length(string_split(first_name, ' ')) > 1
            OR array_length(string_split(last_name, ' ')) > 1
    """).fetchone()[0]

    assert result == 0

