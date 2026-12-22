
import pandas as pd
import glob

file = glob.glob("data/raw/*06_industry_folio_count.csv")[0]
df = pd.read_csv(file)

print("Original rows:", len(df))

df.columns = df.columns.str.strip()
df = df.drop_duplicates()

for col in df.columns:
    if any(x in col.lower() for x in [
        "count", "folio", "number", "value"
    ]):
        df[col] = pd.to_numeric(df[col], errors="coerce")

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].astype("string").str.strip()

df.to_csv(
    "data/processed/industry_folio_count_cleaned.csv",
    index=False
)

print("Cleaned rows:", len(df))
print("Saved successfully!")
