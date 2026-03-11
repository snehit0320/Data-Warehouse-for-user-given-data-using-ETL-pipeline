from __future__ import annotations

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

from .config import DB_URL, SQL_SCHEMA_PATH


def _create_engine():
    return create_engine(DB_URL, future=True)


def init_schema(schema_path: Path | None = None) -> None:
    """
    Create (or recreate) the data warehouse schema in the target database.
    """
    schema_path = schema_path or SQL_SCHEMA_PATH
    sql = schema_path.read_text(encoding="utf-8")
    engine = _create_engine()
    with engine.begin() as conn:
        for statement in filter(None, (s.strip() for s in sql.split(";"))):
            conn.execute(text(statement))


def load_table(df: pd.DataFrame, table_name: str) -> None:
    """
    Load a DataFrame into the database, replacing the table.
    """
    if df.empty:
        return
    engine = _create_engine()
    df.to_sql(table_name, engine, if_exists="append", index=False)


def load_star_schema(tables: dict[str, pd.DataFrame]) -> None:
    """
    Load all dimension and fact tables into the database.
    """
    for name in ["dim_date", "dim_customer", "dim_product", "dim_geography", "fact_sales"]:
        df = tables.get(name)
        if df is not None and not df.empty:
            load_table(df, name)


__all__ = ["init_schema", "load_star_schema"]

