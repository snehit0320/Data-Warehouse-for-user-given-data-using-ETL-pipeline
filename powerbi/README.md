## Power BI Setup for the Sales Data Warehouse

This folder describes how to connect Power BI to the data warehouse and suggested visuals.

### 1. Connect Power BI to the Warehouse

The ETL loads data into an SQLite database at `db/dw_sales.db`.

Power BI does not include a native SQLite connector, so you have two main options:

1. **Use an SQLite ODBC driver** (recommended for learning projects)
   - Install an SQLite ODBC driver (search for “SQLite ODBC driver” for your OS).
   - Create an ODBC data source (DSN) pointing to the `dw_sales.db` file.
   - In Power BI Desktop:
     - Choose **Get Data → ODBC**.
     - Select your DSN and load the tables `dim_date`, `dim_customer`, `dim_product`, `dim_geography`, and `fact_sales`.

2. **Migrate the warehouse to another RDBMS** (e.g., SQL Server)
   - Create the same schema in SQL Server.
   - Use a tool or script to copy data from `dw_sales.db` into SQL Server tables.
   - In Power BI Desktop, use the native **SQL Server** connector.

### 2. Data Model in Power BI

Once tables are loaded, configure relationships:

- `dim_date[date_key]` → `fact_sales[date_key]` (one-to-many, single direction from `dim_date` to `fact_sales`)
- `dim_customer[customer_key]` → `fact_sales[customer_key]`
- `dim_product[product_key]` → `fact_sales[product_key]`
- `dim_geography[geography_key]` → `fact_sales[geography_key]`

Make sure `fact_sales` is the central fact table and dimensions filter it in a star layout.

### 3. Suggested Measures (DAX)

In Power BI, add the following measures on `fact_sales`:

- **Total Sales Amount**

  ```DAX
  Total Sales Amount = SUM ( fact_sales[sales_amount] )
  ```

- **Total Quantity**

  ```DAX
  Total Quantity = SUM ( fact_sales[quantity] )
  ```

- **Total Profit**

  ```DAX
  Total Profit = SUM ( fact_sales[profit] )
  ```

- **Average Discount**

  ```DAX
  Average Discount = AVERAGE ( fact_sales[discount] )
  ```

### 4. Example Dashboards

- **Sales Overview**
  - Cards: `Total Sales Amount`, `Total Profit`, `Total Quantity`.
  - Line chart: `dim_date[date]` on axis, `Total Sales Amount` as values.
  - Clustered column chart: `dim_product[category]` vs `Total Sales Amount`.

- **Customer Performance**
  - Table: `dim_customer[customer_name]`, `segment`, `Total Sales Amount`, `Total Profit`.
  - Bar chart: `segment` vs `Total Sales Amount`.

- **Geography Analysis**
  - Map: `dim_geography[country]`/`city` colored by `Total Sales Amount`.
  - Matrix: `region` and `country` vs `Total Sales Amount` and `Total Profit`.

- **Channel & Discount Analysis**
  - Bar chart: `sales_channel` vs `Total Sales Amount`.
  - Scatter chart: `Average Discount` vs `Total Sales Amount` per `category` or `segment`.

Use slicers for:

- `dim_date[year]`, `dim_date[quarter]`
- `dim_product[category]`
- `dim_customer[segment]`
- `dim_geography[region]`

This will give you an interactive BI layer over the warehouse.

