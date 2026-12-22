
from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = list(RAW_DIR.glob("*08_investor_transactions.csv"))

if not files:
    raise FileNotFoundError("Investor transactions CSV not found.")

df = pd.read_csv(files[0])

print("\n========== TRANSACTION CLEANING ==========")

original_rows = len(df)

# Standardize transaction type
df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.lower()
)

type_mapping = {
    "sip": "SIP",
    "systematic investment plan": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "lump-sum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].map(type_mapping)

# Convert transaction date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# Convert amount to numeric
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

# Standardize KYC status text
df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.title()
)

# Check KYC values actually present in source
print("\nKYC status values:")
print(df["kyc_status"].value_counts(dropna=False))

# Check transaction type values
print("\nTransaction type values after standardization:")
print(df["transaction_type"].value_counts(dropna=False))

# Identify invalid records
invalid_mask = (
    df["transaction_type"].isna()
    | df["transaction_date"].isna()
    | df["amount_inr"].isna()
    | (df["amount_inr"] <= 0)
    | df["kyc_status"].isna()
)

invalid_records = df.loc[invalid_mask].copy()
cleaned = df.loc[~invalid_mask].copy()

# Sort by transaction date
cleaned = cleaned.sort_values("transaction_date")

# Save cleaned dataset
output_file = PROCESSED_DIR / "investor_transactions_cleaned.csv"
cleaned.to_csv(output_file, index=False)

# Save invalid records separately for review
invalid_records.to_csv(
    REPORT_DIR / "invalid_transaction_records.csv",
    index=False
)

# Save summary
summary = pd.DataFrame([{
    "dataset": "investor_transactions",
    "original_rows": original_rows,
    "cleaned_rows": len(cleaned),
    "invalid_rows_removed": len(invalid_records),
    "invalid_amounts_remaining": int(
        (cleaned["amount_inr"] <= 0).sum()
    )
}])

summary.to_csv(
    REPORT_DIR / "transaction_cleaning_summary.csv",
    index=False
)

print("\nOriginal rows:", original_rows)
print("Cleaned rows:", len(cleaned))
print("Invalid rows:", len(invalid_records))
print("Invalid amounts remaining:",
      (cleaned["amount_inr"] <= 0).sum())

print("\nSaved:", output_file)
print("Transaction cleaning completed successfully!")
