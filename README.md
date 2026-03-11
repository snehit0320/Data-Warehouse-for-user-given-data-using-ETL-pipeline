## Data Warehouse & Business Intelligence Project

This project is a small end-to-end example of a sales data warehouse and BI solution.

- **Source data**: Flat-file sales exports (CSV).
- **ETL**: Python scripts (extract → transform → load).
- **Warehouse**: SQLite database with a star schema (fact and dimension tables).
- **BI**: Power BI dashboards built on top of the warehouse.

### Project Structure

- `requirements.txt` – Python dependencies for the ETL.
- `data/raw/` – Input CSV files from source systems.
- `data/processed/` – Cleaned / conformed CSV outputs (optional).
- `db/` – SQLite data warehouse file (`dw_sales.db`).
- `etl/` – ETL scripts (`extract`, `transform`, `load`, and an orchestrating `run_etl.py`).
- `sql/` – SQL scripts defining the warehouse star schema.
- `powerbi/` – Documentation for connecting Power BI and suggested visuals.

### Quick Start

1. **Create virtual environment** (recommended) and install dependencies:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Place your source CSV file(s)** in `data/raw/`. A sample structure and columns are documented in `etl/extract.py`.

3. **Create the warehouse schema** and run the ETL:

   ```bash
   python etl/run_etl.py
   ```

   This will:

   - Read sales CSV(s) from `data/raw/`.
   - Transform them into a clean, conformed format.
   - Load them into the SQLite warehouse `db/dw_sales.db`.

4. **Connect Power BI** to the `dw_sales.db` database (via an SQLite ODBC driver or by first copying into another RDBMS, such as SQL Server) and build dashboards as described in `powerbi/README.md`.

### Customization

- Adjust the **schema** in `sql/schema.sql` (e.g., add more dimensions).
- Extend the **transform** logic in `etl/transform.py` (e.g., additional business rules).
- Swap out **SQLite** for another SQL engine (e.g., SQL Server or PostgreSQL) by updating connection settings in `etl/config.py` and adapting DDL.

