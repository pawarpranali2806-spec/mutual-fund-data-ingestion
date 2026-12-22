
import pandas as pd
import glob

file = glob.glob(
    "data/raw/*07_scheme_performance.csv"
)[0]

df = pd.read_csv(file)

print("Original shape:", df.shape)
print("Columns:", df.columns.tolist())

# Convert performance-related columns to numeric
for col in df.columns:
    name = col.lower()

    if any(word in name for word in [
        "return", "expense", "ratio",
        "alpha", "beta", "sharpe", "volatility"
    ]):
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

# Identify expense ratio columns
expense_columns = [
    col for col in df.columns
    if "expense" in col.lower()
]

# Flag expense ratio anomalies
for col in expense_columns:
    df[col + "_anomaly"] = ~df[col].between(0.1, 2.5)

# Identify return columns
return_columns = [
    col for col in df.columns
    if "return" in col.lower()
]

# Flag unusually high or low returns
for col in return_columns:
    df[col + "_anomaly"] = df[col].abs() > 100

# Remove duplicate rows
df = df.drop_duplicates()

# Save cleaned dataset
df.to_csv(
    "data/processed/scheme_performance_cleaned.csv",
    index=False
)

print("\nOriginal rows:", pd.read_csv(file).shape[0])
print("Cleaned rows:", len(df))
print("Expense columns:", expense_columns)
print("Return columns:", return_columns)
print("\nCleaning completed successfully!")
