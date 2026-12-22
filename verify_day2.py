
import pandas as pd
import sqlite3
from pathlib import Path

print("========== DAY 2 VERIFICATION ==========")

# Check 10 cleaned datasets
datasets = [
    "fund_master",
    "nav_history",
    "aum_by_fund_house",
    "monthly_sip_inflows",
    "category_inflows",
    "industry_folio_count",
    "scheme_performance",
    "investor_transactions",
    "portfolio_holdings",
    "benchmark_indices"
]

for name in datasets:

    path = Path(
        f"data/processed/{name}_cleaned.csv"
    )

    if path.exists():
        df = pd.read_csv(path)
        print(f"PASS: {name} - {len(df)} rows")
    else:
        print(f"MISSING: {name}")

# Check project files
files = [
    "bluestock_mf.db",
    "data_dictionary.md",
    "sql/schema.sql",
    "sql/queries.sql"
]

print("\n========== FILE CHECK ==========")

for file in files:

    if Path(file).exists():
        print("PASS:", file)
    else:
        print("MISSING:", file)

# Check SQLite tables
if Path("bluestock_mf.db").exists():

    connection = sqlite3.connect("bluestock_mf.db")

    tables = pd.read_sql_query(
        "SELECT name FROM sqlite_master WHERE type='table'",
        connection
    )

    print("\n========== DATABASE TABLES ==========")
    print(tables.to_string(index=False))

    connection.close()

print("\nVerification completed!")
