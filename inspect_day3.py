import sqlite3
import pandas as pd

connection = sqlite3.connect("bluestock_mf.db")

print("\n========== BENCHMARK DATA ==========")

benchmark = pd.read_sql_query(
    "SELECT * FROM benchmark_indices",
    connection
)

print("\nColumns:")
print(benchmark.dtypes)

print("\nIndex names:")
print(benchmark["index_name"].unique())

print("\nSample records:")
print(benchmark.head(15).to_string(index=False))

print("\nBenchmark date range:")
print(benchmark.groupby("index_name")["date"].agg(["min", "max", "count"]))

print("\n====NAV DATA =====")

nav = pd.read_sql_query(
    "SELECT * FROM nav_history",
    connection
)

print("Total NAV records:", len(nav))
print("Number of schemes:", nav["amfi_code"].nunique())
print("Date range:", nav["date"].min(), "to", nav["date"].max())

connection.close()