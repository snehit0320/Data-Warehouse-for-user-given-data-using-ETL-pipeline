from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_RAW_DIR = BASE_DIR / "data" / "raw"
DATA_PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_DIR = BASE_DIR / "db"
DB_DIR.mkdir(parents=True, exist_ok=True)

SQL_SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

DB_URL = f"sqlite:///{DB_DIR / 'dw_sales.db'}"

