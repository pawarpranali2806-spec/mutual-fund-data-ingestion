
import pandas as pd
import glob

file = glob.glob("data/raw/*04_monthly_sip_inflows.csv")[0]
df = pd.read_csv(file)

print("Original rows:", len(df))

df.columns = df.columns.str.strip()
df = df.drop_duplicates()

for col in df.columns:
    if "date" in col.lower() or "month" in col.lower():
        parsed = pd.to_datetime(df[col], errors="coerce")
        if parsed.notna().any():
            df[col] = parsed

    if any(x in col.lower() for x in [
        "inflow", "amount", "growth", "count"
    ]):
        df[col] = pd.to_numeric(df[col], errors="coerce")

df.to_csv(
    "data/processed/monthly_sip_inflows_cleaned.csv",
    index=False
)

print("Cleaned rows:", len(df))
print("Missing values:\n", df.isnull().sum())
print("Saved successfully!")
