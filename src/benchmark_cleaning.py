
import pandas as pd
import glob

file = glob.glob("data/raw/*10_benchmark_indices.csv")[0]
df = pd.read_csv(file)

print("Original rows:", len(df))

df.columns = df.columns.str.strip()
df = df.drop_duplicates()

for col in df.columns:
    if "date" in col.lower():
        df[col] = pd.to_datetime(
            df[col], errors="coerce"
        )

    elif any(x in col.lower() for x in [
        "value", "index", "return", "close", "price"
    ]):
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

df.to_csv(
    "data/processed/benchmark_indices_cleaned.csv",
    index=False
)

print("Cleaned rows:", len(df))
print("Saved successfully!")
