
from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Find original NAV history file
nav_files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not nav_files:
    raise FileNotFoundError("NAV history CSV not found.")

nav_file = nav_files[0]
nav = pd.read_csv(nav_file)

print("\n========== NAV HISTORY CLEANING ==========")

original_rows = len(nav)

# Convert columns to correct data types
nav["amfi_code"] = pd.to_numeric(nav["amfi_code"], errors="coerce")
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

# Remove records with invalid scheme code or date
nav = nav.dropna(subset=["amfi_code", "date"])

# Sort by scheme code and date
nav = nav.sort_values(["amfi_code", "date"])

# Forward-fill missing NAV within each scheme
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

# Remove duplicate scheme/date records
duplicates_removed = nav.duplicated(
    subset=["amfi_code", "date"]
).sum()

nav = nav.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Remove missing and non-positive NAV values
invalid_nav = nav["nav"].isna() | (nav["nav"] <= 0)
invalid_nav_count = int(invalid_nav.sum())
nav = nav.loc[~invalid_nav].copy()

# Save cleaned data
nav["amfi_code"] = nav["amfi_code"].astype("int64")

output_file = PROCESSED_DIR / "nav_history_cleaned.csv"
nav.to_csv(output_file, index=False)

print("Original rows:", original_rows)
print("Final rows:", len(nav))
print("Duplicates removed:", duplicates_removed)
print("Invalid NAV records removed:", invalid_nav_count)
print("Missing NAV values remaining:", nav["nav"].isna().sum())
print("NAV <= 0 remaining:", (nav["nav"] <= 0).sum())
print("Saved:", output_file)

# Save cleaning summary
summary = pd.DataFrame([{
    "dataset": "nav_history",
    "original_rows": original_rows,
    "cleaned_rows": len(nav),
    "duplicates_removed": duplicates_removed,
    "invalid_nav_removed": invalid_nav_count
}])

summary.to_csv(
    REPORT_DIR / "nav_cleaning_summary.csv",
    index=False
)

print("\nNAV cleaning completed successfully!")

from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Find original NAV history file
nav_files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not nav_files:
    raise FileNotFoundError("NAV history CSV not found.")

nav_file = nav_files[0]
nav = pd.read_csv(nav_file)

print("\n========== NAV HISTORY CLEANING ==========")

original_rows = len(nav)

# Convert columns to correct data types
nav["amfi_code"] = pd.to_numeric(nav["amfi_code"], errors="coerce")
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

# Remove records with invalid scheme code or date
nav = nav.dropna(subset=["amfi_code", "date"])

# Sort by scheme code and date
nav = nav.sort_values(["amfi_code", "date"])

# Forward-fill missing NAV within each scheme
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

# Remove duplicate scheme/date records
duplicates_removed = nav.duplicated(
    subset=["amfi_code", "date"]
).sum()

nav = nav.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Remove missing and non-positive NAV values
invalid_nav = nav["nav"].isna() | (nav["nav"] <= 0)
invalid_nav_count = int(invalid_nav.sum())
nav = nav.loc[~invalid_nav].copy()

# Save cleaned data
nav["amfi_code"] = nav["amfi_code"].astype("int64")

output_file = PROCESSED_DIR / "nav_history_cleaned.csv"
nav.to_csv(output_file, index=False)

print("Original rows:", original_rows)
print("Final rows:", len(nav))
print("Duplicates removed:", duplicates_removed)
print("Invalid NAV records removed:", invalid_nav_count)
print("Missing NAV values remaining:", nav["nav"].isna().sum())
print("NAV <= 0 remaining:", (nav["nav"] <= 0).sum())
print("Saved:", output_file)

# Save cleaning summary
summary = pd.DataFrame([{
    "dataset": "nav_history",
    "original_rows": original_rows,
    "cleaned_rows": len(nav),
    "duplicates_removed": duplicates_removed,
    "invalid_nav_removed": invalid_nav_count
}])

summary.to_csv(
    REPORT_DIR / "nav_cleaning_summary.csv",
    index=False
)

print("\nNAV cleaning completed successfully!")

from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
REPORT_DIR = Path("reports")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Find original NAV history file
nav_files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not nav_files:
    raise FileNotFoundError("NAV history CSV not found.")

nav_file = nav_files[0]
nav = pd.read_csv(nav_file)

print("\n========== NAV HISTORY CLEANING ==========")

original_rows = len(nav)

# Convert columns to correct data types
nav["amfi_code"] = pd.to_numeric(nav["amfi_code"], errors="coerce")
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

# Remove records with invalid scheme code or date
nav = nav.dropna(subset=["amfi_code", "date"])

# Sort by scheme code and date
nav = nav.sort_values(["amfi_code", "date"])

# Forward-fill missing NAV within each scheme
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

# Remove duplicate scheme/date records
duplicates_removed = nav.duplicated(
    subset=["amfi_code", "date"]
).sum()

nav = nav.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Remove missing and non-positive NAV values
invalid_nav = nav["nav"].isna() | (nav["nav"] <= 0)
invalid_nav_count = int(invalid_nav.sum())
nav = nav.loc[~invalid_nav].copy()

# Save cleaned data
nav["amfi_code"] = nav["amfi_code"].astype("int64")

output_file = PROCESSED_DIR / "nav_history_cleaned.csv"
nav.to_csv(output_file, index=False)

print("Original rows:", original_rows)
print("Final rows:", len(nav))
print("Duplicates removed:", duplicates_removed)
print("Invalid NAV records removed:", invalid_nav_count)
print("Missing NAV values remaining:", nav["nav"].isna().sum())
print("NAV <= 0 remaining:", (nav["nav"] <= 0).sum())
print("Saved:", output_file)

# Save cleaning summary
summary = pd.DataFrame([{
    "dataset": "nav_history",
    "original_rows": original_rows,
    "cleaned_rows": len(nav),
    "duplicates_removed": duplicates_removed,
    "invalid_nav_removed": invalid_nav_count
}])

summary.to_csv(
    REPORT_DIR / "nav_cleaning_summary.csv",
    index=False
)

print("\nNAV cleaning completed successfully!")
