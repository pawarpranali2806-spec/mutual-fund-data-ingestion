import sqlite3
import pandas as pd

csv_path = "data/raw/1788499982615-f9647ab2-10_benchmark_indices.csv"
db_path = "bluestock_mf.db"

# Load original benchmark data
df = pd.read_csv(csv_path)

# Validate
print("Index names:", df["index_name"].unique())
print("Total records:", len(df))

# Replace only the benchmark table
conn = sqlite3.connect(db_path)

df.to_sql(
    "benchmark_indices",
    conn,
    if_exists="replace",
    index=False
)

# Verify
check = pd.read_sql_query(
    "SELECT index_name, COUNT(*) AS records "
    "FROM benchmark_indices GROUP BY index_name",
    conn
)

print("\nUpdated benchmark table:")
print(check)

conn.close()
print("\nBenchmark table repaired successfully!")