from __future__ import annotations

import pandas as pd


def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalize column names and ensure expected fields exist.
    """
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # Rename common variants if needed
    rename_map = {
        "orderdate": "order_date",
        "orderid": "order_id",
        "customername": "customer_name",
        "productname": "product_name",
    }
    df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

    # Ensure numeric fields are numeric
    for col in ["quantity", "unit_price", "discount", "profit"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def transform_sales(raw_df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """
    Transform raw sales data into star-schema dimension and fact tables.
    Returns a dictionary of DataFrames: dim_date, dim_customer, dim_product,
    dim_geography, fact_sales.
    """
    if raw_df.empty:
        return {
            "dim_date": pd.DataFrame(),
            "dim_customer": pd.DataFrame(),
            "dim_product": pd.DataFrame(),
            "dim_geography": pd.DataFrame(),
            "fact_sales": pd.DataFrame(),
        }

    df = _standardize_columns(raw_df)

    # Parse dates
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])

    # Sales amount
    df["quantity"] = df["quantity"].fillna(0)
    df["unit_price"] = df["unit_price"].fillna(0)
    df["discount"] = df["discount"].fillna(0)
    df["sales_amount"] = df["quantity"] * df["unit_price"] * (1 - df["discount"])

    # ----- Dimension: Date -----
    date_dim = (
        df[["order_date"]]
        .drop_duplicates()
        .assign(
            date_key=lambda x: x["order_date"].dt.strftime("%Y%m%d").astype(int),
            year=lambda x: x["order_date"].dt.year,
            quarter=lambda x: x["order_date"].dt.quarter,
            month=lambda x: x["order_date"].dt.month,
            month_name=lambda x: x["order_date"].dt.month_name(),
            day=lambda x: x["order_date"].dt.day,
            day_of_week=lambda x: x["order_date"].dt.weekday + 1,
            day_name=lambda x: x["order_date"].dt.day_name(),
            week_of_year=lambda x: x["order_date"].dt.isocalendar().week.astype(int),
        )
    )
    date_dim = date_dim[
        [
            "date_key",
            "order_date",
            "year",
            "quarter",
            "month",
            "month_name",
            "day",
            "day_of_week",
            "day_name",
            "week_of_year",
        ]
    ].rename(columns={"order_date": "date"})

    # ----- Dimension: Customer -----
    customer_cols = ["customer_id", "customer_name", "segment"]
    existing_customer_cols = [c for c in customer_cols if c in df.columns]
    customer_dim = df[existing_customer_cols].drop_duplicates().copy()
    customer_dim.insert(0, "customer_key", range(1, len(customer_dim) + 1))

    # ----- Dimension: Product -----
    product_cols = ["product_id", "product_name", "category", "subcategory"]
    existing_product_cols = [c for c in product_cols if c in df.columns]
    product_dim = df[existing_product_cols].drop_duplicates().copy()
    product_dim.insert(0, "product_key", range(1, len(product_dim) + 1))

    # ----- Dimension: Geography -----
    geo_cols = ["country", "city", "state", "region"]
    existing_geo_cols = [c for c in geo_cols if c in df.columns]
    geography_dim = df[existing_geo_cols].drop_duplicates().copy()
    geography_dim.insert(0, "geography_key", range(1, len(geography_dim) + 1))

    # ----- Fact: Sales -----
    # Map natural keys to surrogate keys
    df = df.merge(
        date_dim[["date_key", "date"]],
        left_on="order_date",
        right_on="date",
        how="left",
    )
    df = df.drop(columns=["date"])

    if not customer_dim.empty:
        df = df.merge(
            customer_dim[["customer_key", "customer_id"]],
            on="customer_id",
            how="left",
        )
    if not product_dim.empty:
        df = df.merge(
            product_dim[["product_key", "product_id"]],
            on="product_id",
            how="left",
        )
    if not geography_dim.empty:
        merge_cols = ["country", "city", "state", "region"]
        geo_merge_cols = [c for c in merge_cols if c in geography_dim.columns]
        if geo_merge_cols:
            df = df.merge(
                geography_dim[["geography_key", *geo_merge_cols]],
                on=geo_merge_cols,
                how="left",
            )

    fact_cols = [
        "order_id",
        "date_key",
        "customer_key",
        "product_key",
        "geography_key",
        "quantity",
        "unit_price",
        "discount",
        "sales_amount",
        "profit",
        "sales_channel",
    ]
    fact_existing = [c for c in fact_cols if c in df.columns]
    fact_sales = df[fact_existing].copy()

    return {
        "dim_date": date_dim,
        "dim_customer": customer_dim,
        "dim_product": product_dim,
        "dim_geography": geography_dim,
        "fact_sales": fact_sales,
    }


__all__ = ["transform_sales"]

