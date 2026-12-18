
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

def load_all_datasets():

    csv_files = sorted(RAW_DIR.glob("*.csv"))

    print("=" * 70)
    print("MUTUAL FUND DATA INGESTION - DATASET INSPECTION")
    print("=" * 70)

    print(f"\nTotal CSV datasets found: {len(csv_files)}")

    if len(csv_files) != 10:
        print("WARNING: Expected 10 original CSV datasets.")

    summary = []

    for file in csv_files:

        print("\n" + "=" * 70)
        print(f"DATASET: {file.name}")
        print("=" * 70)

        try:
            df = pd.read_csv(file)

            print("\n1. SHAPE:")
            print(df.shape)

            print("\n2. DATA TYPES:")
            print(df.dtypes)

            print("\n3. FIRST 5 ROWS:")
            print(df.head())

            missing = df.isnull().sum()
            duplicates = df.duplicated().sum()

            print("\n4. MISSING VALUES:")
            print(missing[missing > 0] if missing.any() else "No missing values")

            print("\n5. DUPLICATE ROWS:")
            print(duplicates)

            print("\n6. COLUMN NAMES:")
            print(df.columns.tolist())

            # Record dataset quality information
            summary.append({
                "dataset": file.name,
                "rows": df.shape[0],
                "columns": df.shape[1],
                "missing_values": int(df.isnull().sum().sum()),
                "duplicate_rows": int(duplicates)
            })

        except Exception as error:
            print(f"ERROR: Could not load {file.name}: {error}")

    # Save inspection summary
    if summary:
        summary_df = pd.DataFrame(summary)
        output_file = REPORT_DIR / "dataset_inspection_summary.csv"
        summary_df.to_csv(output_file, index=False)

        print("\n" + "=" * 70)
        print("DATASET INSPECTION SUMMARY")
        print("=" * 70)
        print(summary_df.to_string(index=False))
        print(f"\nSummary saved to: {output_file}")


if __name__ == "__main__":
    load_all_datasets()
