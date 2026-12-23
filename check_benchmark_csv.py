import pandas as pd
import glob
import os

files = glob.glob("data/raw/*.csv")

for file in files:
    if "benchmark" in os.path.basename(file).lower():
        print("\nFILE:", file)

        df = pd.read_csv(file)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nFirst 15 rows:")
        print(df.head(15).to_string(index=False))

        print("\nUnique index names:")
        if "index_name" in df.columns:
            print(df["index_name"].unique())