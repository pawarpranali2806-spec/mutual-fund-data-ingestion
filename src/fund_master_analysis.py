
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

# Locate original datasets
fund_files = list(RAW_DIR.glob("*01_fund_master.csv"))
nav_files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not fund_files or not nav_files:
    raise FileNotFoundError(
        "Fund master or NAV history CSV not found in data/raw"
    )

fund = pd.read_csv(fund_files[0])
nav = pd.read_csv(nav_files[0])

print("=" * 60)
print("FUND MASTER EXPLORATION")
print("=" * 60)

for column in [
    "fund_house",
    "category",
    "sub_category",
    "risk_category"
]:
    print(f"\nUnique {column}:")
    print(sorted(fund[column].dropna().unique()))

print("\nTotal funds:", len(fund))
print("Unique AMFI codes:", fund["amfi_code"].nunique())

print("\nAMFI SCHEME CODE STRUCTURE")
print("AMFI codes are scheme identifiers used to identify mutual fund schemes.")
print("The code itself should be treated as an identifier, not decoded as a category.")

# AMFI validation
print("\n" + "=" * 60)
print("AMFI CODE VALIDATION")
print("=" * 60)

fund_codes = set(fund["amfi_code"].dropna().astype(int))
nav_codes = set(nav["amfi_code"].dropna().astype(int))

matched = fund_codes.intersection(nav_codes)
missing = fund_codes - nav_codes
extra = nav_codes - fund_codes

print("\nFund master unique codes:", len(fund_codes))
print("NAV history unique codes:", len(nav_codes))
print("Matched codes:", len(matched))
print("Codes missing from NAV history:", len(missing))
print("Extra codes in NAV history:", len(extra))

print("\nMissing AMFI codes:")
print(sorted(missing))

print("\nExtra AMFI codes:")
print(sorted(extra))

# Save validation results
validation = pd.DataFrame({
    "amfi_code": sorted(fund_codes),
    "present_in_nav_history": [
        code in nav_codes for code in sorted(fund_codes)
    ]
})

validation.to_csv(
    REPORT_DIR / "amfi_code_validation.csv",
    index=False
)

# Data quality report
report = f"""
MUTUAL FUND DATA QUALITY SUMMARY

Total funds in fund master: {len(fund)}
Unique fund master AMFI codes: {len(fund_codes)}
Unique NAV history AMFI codes: {len(nav_codes)}

Matched AMFI codes: {len(matched)}
Missing AMFI codes: {len(missing)}
Extra NAV codes: {len(extra)}

Missing codes: {sorted(missing)}
Extra codes: {sorted(extra)}

Missing values in fund master: {fund.isnull().sum().sum()}
Duplicate rows in fund master: {fund.duplicated().sum()}

Missing values in NAV history: {nav.isnull().sum().sum()}
Duplicate rows in NAV history: {nav.duplicated().sum()}
"""

(REPORT_DIR / "data_quality_summary.txt").write_text(
    report, encoding="utf-8"
)

print("\nData quality summary saved successfully!")
