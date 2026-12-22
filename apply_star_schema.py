import sqlite3
import pandas as pd

DB_NAME = "bluestock_mf.db"

connection = sqlite3.connect(DB_NAME)
connection.execute("PRAGMA foreign_keys = OFF")

cursor = connection.cursor()

# Remove only previously created star-schema tables.
# Raw dataset tables will remain untouched.
for table in [
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "dim_date",
    "dim_fund"
]:
    cursor.execute(f"DROP TABLE IF EXISTS {table}")

# Create star-schema tables using schema.sql
with open("sql/schema.sql", "r", encoding="utf-8") as file:
    schema = file.read()

connection.executescript(schema)
connection.execute("PRAGMA foreign_keys = ON")

# 1. Populate fund dimension
funds = pd.read_sql_query("""
    SELECT DISTINCT amfi_code, scheme_name, fund_house, category
    FROM fund_master
""", connection)

funds.to_sql("dim_fund", connection, if_exists="append", index=False)

# 2. Populate date dimension
date_frames = []

for table, column in [
    ("nav_history", "date"),
    ("investor_transactions", "transaction_date"),
    ("aum_by_fund_house", "date")
]:
    dates = pd.read_sql_query(
        f'SELECT "{column}" FROM "{table}"',
        connection
    )
    date_frames.append(dates.iloc[:, 0])

all_dates = pd.concat(date_frames, ignore_index=True)

all_dates = pd.to_datetime(all_dates, errors="coerce").dropna()
all_dates = all_dates.dt.strftime("%Y-%m-%d").drop_duplicates()

date_dimension = pd.DataFrame({"full_date": all_dates})
date_dimension["day"] = pd.to_datetime(date_dimension["full_date"]).dt.day
date_dimension["month"] = pd.to_datetime(date_dimension["full_date"]).dt.month
date_dimension["quarter"] = pd.to_datetime(date_dimension["full_date"]).dt.quarter
date_dimension["year"] = pd.to_datetime(date_dimension["full_date"]).dt.year

date_dimension.to_sql(
    "dim_date", connection, if_exists="append", index=False
)

# 3. Populate NAV fact
nav = pd.read_sql_query("""
    SELECT amfi_code, date, nav
    FROM nav_history
""", connection)

nav.to_sql("fact_nav", connection, if_exists="append", index=False)

# 4. Populate transaction fact
transactions = pd.read_sql_query("""
    SELECT investor_id, amfi_code, transaction_date,
           transaction_type, amount_inr, state, kyc_status
    FROM investor_transactions
""", connection)

transactions.to_sql(
    "fact_transactions", connection, if_exists="append", index=False
)

# 5. Populate performance fact
performance = pd.read_sql_query("""
    SELECT amfi_code, sortino_ratio, std_dev_ann_pct,
           max_drawdown_pct, aum_crore, expense_ratio_pct,
           morningstar_rating, risk_grade,
           expense_ratio_pct_anomaly,
           return_1yr_pct_anomaly,
           return_3yr_pct_anomaly,
           return_5yr_pct_anomaly
    FROM scheme_performance
""", connection)

performance.to_sql(
    "fact_performance", connection, if_exists="append", index=False
)

# 6. Populate AUM fact
aum = pd.read_sql_query("""
    SELECT fund_house, aum_crore AS aum
    FROM aum_by_fund_house
""", connection)

aum.to_sql("fact_aum", connection, if_exists="append", index=False)

# Verify row counts
print("\n========== STAR SCHEMA VERIFICATION ==========")

for table in [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]:
    count = cursor.execute(
        f'SELECT COUNT(*) FROM "{table}"'
    ).fetchone()[0]

    print(f"{table}: {count} rows")

# Check foreign key integrity
print("\nForeign key errors:")
print(cursor.execute("PRAGMA foreign_key_check").fetchall())

connection.commit()
connection.close()

print("\nSTAR SCHEMA CREATED AND POPULATED SUCCESSFULLY!")