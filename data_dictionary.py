
import pandas as pd
from pathlib import Path

folder = Path("data/processed")

datasets = [
    "fund_master",
    "nav_history",
    "aum_by_fund_house",
    "monthly_sip_inflows",
    "category_inflows",
    "industry_folio_count",
    "scheme_performance",
    "investor_transactions",
    "portfolio_holdings",
    "benchmark_indices"
]

with open(
    "data_dictionary.md",
    "w",
    encoding="utf-8"
) as file:

    file.write("# Mutual Fund Data Dictionary\n\n")
    file.write("## Project: Mutual Fund Data Ingestion\n\n")
    file.write("This document describes the cleaned datasets ")
    file.write("used in the project.\n\n")

    for name in datasets:

        path = folder / f"{name}_cleaned.csv"

        if not path.exists():
            print("Missing:", path)
            continue

        df = pd.read_csv(path)

        file.write(f"## {name}\n\n")
        file.write(f"Total Records: {len(df)}\n\n")
        file.write("| Column | Data Type | Description |\n")
        file.write("|---|---|---|\n")

        for column in df.columns:

            dtype = str(df[column].dtype)
            description = column.replace("_", " ").title()

            file.write(
                f"| {column} | {dtype} | {description} |\n"
            )

        file.write("\n")

print("Data dictionary created successfully!")
