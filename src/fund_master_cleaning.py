
import pandas as pd
import glob
from pathlib import Path

file = glob.glob("data/raw/*01_fund_master.csv")[0]
df = pd.read_csv(file)

print("Original rows:", len(df))

df.columns = df.columns.str.strip()
df = df.drop_duplicates()

for col in df.select_dtypes(include=["object"]).columns:
    df[col] = df[col].astype("string").str.strip()

df.to_csv(
    "data/processed/fund_master_cleaned.csv",
    index=False
)

print("Cleaned rows:", len(df))
print("Saved successfully!")
