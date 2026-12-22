
import pandas as pd
from sqlalchemy import create_engine, inspect
from pathlib import Path

# Project paths
PROCESSED = Path("data/processed")

# Create SQLite database
engine = create_engine("sqlite:///bluestock_mf.db")

# All 10 cleaned datasets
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

print("========== DATABASE LOADING ==========")

for name in datasets:

    file_path = PROCESSED / f"{name}_cleaned.csv"

    if not file_path.exists():
        print(f"FILE NOT FOUND: {file_path}")
        continue

    df = pd.read_csv(file_path)

    # Load data into SQLite
    df.to_sql(
        name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{name}: {len(df)} rows loaded")

# Verify database tables
print("\n========== DATABASE VERIFICATION ==========")

inspector = inspect(engine)

for table in inspector.get_table_names():

    with engine.connect() as connection:

        from sqlalchemy import text

        result = connection.execute(
            text(f'SELECT COUNT(*) FROM "{table}"')
        )

        count = result.scalar()

    print(f"{table}: {count} rows")

print("\nDatabase loading completed successfully!")
print("Database: bluestock_mf.db")
