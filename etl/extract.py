from pathlib import Path
from typing import List

import pandas as pd

from .config import DATA_RAW_DIR


def list_source_files(directory: Path | None = None) -> List[Path]:
    """
    Return all CSV files in the raw data directory.
    """
    directory = directory or DATA_RAW_DIR
    directory.mkdir(parents=True, exist_ok=True)
    return sorted(directory.glob("*.csv"))


def read_sales_data(files: List[Path]) -> pd.DataFrame:
    """
    Read and concatenate all sales CSVs into a single DataFrame.

    Expected columns (can be mapped/renamed later):
    - order_id
    - order_date
    - customer_id
    - customer_name
    - segment
    - product_id
    - product_name
    - category
    - subcategory
    - quantity
    - unit_price
    - discount
    - sales_channel
    - country
    - city
    - state
    - region
    - profit (optional)
    """
    frames: list[pd.DataFrame] = []
    for file in files:
        df = pd.read_csv(file)
        df["__source_file"] = file.name
        frames.append(df)

    if not frames:
        return pd.DataFrame()

    return pd.concat(frames, ignore_index=True)


__all__ = ["list_source_files", "read_sales_data"]

