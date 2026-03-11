from pathlib import Path

from .config import DATA_RAW_DIR
from .extract import list_source_files, read_sales_data
from .transform import transform_sales
from .load import init_schema, load_star_schema


def run_etl() -> None:
    """
    Orchestrate the ETL: extract CSVs, transform, and load into the warehouse.
    """
    DATA_RAW_DIR.mkdir(parents=True, exist_ok=True)

    files = list_source_files()
    if not files:
        print(f"No CSV files found in {DATA_RAW_DIR}. Place source files there and rerun.")
        return

    print(f"Found {len(files)} source file(s). Extracting...")
    raw_df = read_sales_data(files)
    print(f"Extracted {len(raw_df)} rows.")

    print("Transforming data...")
    tables = transform_sales(raw_df)

    print("Initializing schema...")
    init_schema()

    print("Loading tables into warehouse...")
    load_star_schema(tables)

    print("ETL completed successfully.")


if __name__ == "__main__":
    run_etl()

