from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"
WAREHOUSE_DIR = BASE_DIR / "data" / "warehouse"