
import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

# =====================================================
# 1. CONFIGURATION
# =====================================================

DB_PATH = "bluestock_mf.db"
RISK_FREE_RATE = 0.065
TRADING_DAYS = 252

# =====================================================
# 2. LOAD DATA
# =====================================================

print("\nLoading project data...")

conn = sqlite3.connect(DB_PATH)

nav = pd.read_sql_query(
    "SELECT * FROM nav_history", conn
)

benchmark = pd.read_sql_query(
    "SELECT * FROM benchmark_indices", conn
)

funds = pd.read_sql_query(
    """
    SELECT
        amfi_code,
        scheme_name,
        fund_house,
        expense_ratio_pct
    FROM fund_master
    """,
    conn
)

conn.close()

# Convert data types
nav["date"] = pd.to_datetime(nav["date"])
benchmark["date"] = pd.to_datetime(benchmark["date"])

nav["amfi_code"] = pd.to_numeric(
    nav["amfi_code"], errors="coerce"
)

benchmark["close_value"] = pd.to_numeric(
    benchmark["close_value"], errors="coerce"
)

nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

# Remove invalid records
nav = nav.dropna(
    subset=["amfi_code", "date", "nav"]
)

benchmark = benchmark.dropna(
    subset=["index_name", "date", "close_value"]
)

# Sort and remove duplicate observations
nav = (
    nav.sort_values(["amfi_code", "date"])
       .drop_duplicates(["amfi_code", "date"])
       .reset_index(drop=True)
)

benchmark = (
    benchmark.sort_values(["index_name", "date"])
             .drop_duplicates(["index_name", "date"])
             .reset_index(drop=True)
)

print("NAV records:", len(nav))
print("Number of schemes:", nav["amfi_code"].nunique())
print("Benchmark records:", len(benchmark))
print("Benchmark indices:", benchmark["index_name"].unique())

# =====================================================
# 3. DAILY RETURNS
# =====================================================

print("\nCalculating daily returns...")

nav["daily_return"] = (
    nav.groupby("amfi_code")["nav"].pct_change()
)

# Remove infinite values
nav["daily_return"] = nav["daily_return"].replace(
    [np.inf, -np.inf], np.nan
)

# Validate return distribution
print("\nDaily return statistics:")
print(nav["daily_return"].describe())

# =====================================================
# 4. CAGR CALCULATION
# =====================================================

def calculate_cagr(group, years):

    group = group.sort_values("date")

    end_row = group.iloc[-1]
    end_date = end_row["date"]

    cutoff_date = end_date - pd.DateOffset(years=years)

    eligible = group[group["date"] <= cutoff_date]

    if eligible.empty:
        return np.nan

    start_row = eligible.iloc[-1]

    start_nav = start_row["nav"]
    end_nav = end_row["nav"]

    actual_days = (
        end_row["date"] - start_row["date"]
    ).days

    if start_nav <= 0 or end_nav <= 0 or actual_days <= 0:
        return np.nan

    cagr = (
        (end_nav / start_nav) ** (365.25 / actual_days) - 1
    ) * 100

    return cagr


# =====================================================
# 5. SHARPE, SORTINO AND MAXIMUM DRAWDOWN
# =====================================================

print("\nCalculating risk and return metrics...")

risk_free_daily = RISK_FREE_RATE / TRADING_DAYS

performance_metrics = []

for code, group in nav.groupby("amfi_code"):

    group = (
        group.sort_values("date")
             .reset_index(drop=True)
             .copy()
    )

    returns = group["daily_return"].dropna()

    if len(returns) < 2:
        continue

    # -----------------------------
    # CAGR
    # -----------------------------

    cagr_1yr = calculate_cagr(group, 1)
    cagr_3yr = calculate_cagr(group, 3)
    cagr_5yr = calculate_cagr(group, 5)

    # -----------------------------
    # SHARPE RATIO
    # -----------------------------

    excess_returns = returns - risk_free_daily

    daily_std = returns.std()

    if pd.notna(daily_std) and daily_std > 0:

        sharpe = (
            excess_returns.mean() / daily_std
        ) * np.sqrt(TRADING_DAYS)

    else:
        sharpe = np.nan

    # -----------------------------
    # SORTINO RATIO
    # -----------------------------

    negative_returns = returns[returns < 0]

    downside_std = negative_returns.std()

    if pd.notna(downside_std) and downside_std > 0:

        sortino = (
            excess_returns.mean() / downside_std
        ) * np.sqrt(TRADING_DAYS)

    else:
        sortino = np.nan

    # -----------------------------
    # MAXIMUM DRAWDOWN
    # -----------------------------

    group["running_max"] = group["nav"].cummax()

    group["drawdown"] = (
        group["nav"] / group["running_max"] - 1
    )

    trough_position = group["drawdown"].idxmin()

    trough_row = group.loc[trough_position]

    # Find the highest NAV reached before the trough
    peak_position = group.loc[
        :trough_position, "nav"
    ].idxmax()

    peak_row = group.loc[peak_position]

    max_drawdown = group["drawdown"].min() * 100

    performance_metrics.append({

        "amfi_code": code,

        "CAGR_1yr_pct": cagr_1yr,
        "CAGR_3yr_pct": cagr_3yr,
        "CAGR_5yr_pct": cagr_5yr,

        "Sharpe_Ratio": sharpe,
        "Sortino_Ratio": sortino,

        "Max_Drawdown_pct": max_drawdown,

        "Drawdown_Peak_Date": peak_row["date"],
        "Drawdown_Trough_Date": trough_row["date"]

    })


metrics = pd.DataFrame(performance_metrics)

print("Risk and return metrics calculated.")
print("Funds processed:", len(metrics))

# =====================================================
# 6. ALPHA AND BETA USING NIFTY100
# =====================================================

print("\nCalculating Alpha and Beta against NIFTY100...")

nifty100 = benchmark[
    benchmark["index_name"] == "NIFTY100"
].copy()

nifty100 = nifty100.sort_values("date").copy()

nifty100["benchmark_return"] = (
    nifty100["close_value"].pct_change()
)

nifty100["benchmark_return"] = (
    nifty100["benchmark_return"].replace(
        [np.inf, -np.inf], np.nan
    )
)

benchmark_returns = nifty100[
    ["date", "benchmark_return"]
].dropna()

alpha_beta_results = []

for code, group in nav.groupby("amfi_code"):

    fund_returns = group[
        ["date", "daily_return"]
    ].dropna()

    # Match fund and benchmark observations by date
    merged = fund_returns.merge(
        benchmark_returns,
        on="date",
        how="inner"
    ).dropna()

    if len(merged) < 30:
        continue

    fund_std = merged["daily_return"].std()
    benchmark_std = merged["benchmark_return"].std()

    if fund_std <= 0 or benchmark_std <= 0:
        continue

    result = linregress(
        merged["benchmark_return"],
        merged["daily_return"]
    )

    alpha_beta_results.append({

        "amfi_code": code,

        "Alpha_Annualized_pct": (
            result.intercept * TRADING_DAYS * 100
        ),

        "Beta": result.slope,

        "Regression_R2": result.rvalue ** 2,

        "Correlation": result.rvalue,

        "Observations": len(merged),

        "Fund_Return_Std": fund_std,

        "Benchmark_Return_Std": benchmark_std

    })


alpha_beta = pd.DataFrame(alpha_beta_results)

print("\nNIFTY100 daily return standard deviation:",
      benchmark_returns["benchmark_return"].std())

print("\nAlpha and Beta results:")
print(alpha_beta.head(10).to_string(index=False))

# =====================================================
# 7. FUND SCORECARD (0-100)
# =====================================================

print("\nPreparing fund scorecard...")

scorecard = (
    funds.merge(
        metrics,
        on="amfi_code",
        how="left"
    )
    .merge(
        alpha_beta,
        on="amfi_code",
        how="left"
    )
)

# Higher return = better rank
scorecard["Return_Rank"] = (
    scorecard["CAGR_3yr_pct"].rank(
        pct=True, ascending=True
    )
)

# Higher Sharpe = better rank
scorecard["Sharpe_Rank"] = (
    scorecard["Sharpe_Ratio"].rank(
        pct=True, ascending=True
    )
)

# Higher alpha = better rank
scorecard["Alpha_Rank"] = (
    scorecard["Alpha_Annualized_pct"].rank(
        pct=True, ascending=True
    )
)

# Lower expense ratio = better rank
scorecard["Expense_Rank"] = (
    scorecard["expense_ratio_pct"].rank(
        pct=True, ascending=False
    )
)

# Less negative drawdown = better rank
scorecard["Drawdown_Rank"] = (
    scorecard["Max_Drawdown_pct"].rank(
        pct=True, ascending=True
    )
)

# Composite score
scorecard["Fund_Score"] = (

    0.30 * scorecard["Return_Rank"] +

    0.25 * scorecard["Sharpe_Rank"] +

    0.20 * scorecard["Alpha_Rank"] +

    0.15 * scorecard["Expense_Rank"] +

    0.10 * scorecard["Drawdown_Rank"]

) * 100

scorecard = scorecard.sort_values(
    "Fund_Score",
    ascending=False
)

# Save scorecard
scorecard.to_csv(
    "fund_scorecard.csv",
    index=False
)

print("\nFund Scorecard:")
print(
    scorecard[
        [
            "scheme_name",
            "CAGR_3yr_pct",
            "Sharpe_Ratio",
            "Alpha_Annualized_pct",
            "Fund_Score"
        ]
    ].to_string(index=False)
)

# =====================================================
# 8. SAVE ALPHA AND BETA
# =====================================================

alpha_beta.to_csv(
    "alpha_beta.csv",
    index=False
)

# =====================================================
# 9. BENCHMARK COMPARISON CHART
# =====================================================

print("\nGenerating benchmark comparison chart...")

latest_date = nav["date"].max()

start_3yr = latest_date - pd.DateOffset(years=3)

top5 = scorecard.dropna(
    subset=["Fund_Score"]
).head(5)

plt.figure(figsize=(14, 8))

# Plot top five funds
for _, fund in top5.iterrows():

    group = nav[
        (nav["amfi_code"] == fund["amfi_code"]) &
        (nav["date"] >= start_3yr)
    ].sort_values("date").copy()

    if group.empty:
        continue

    group["growth"] = (
        group["nav"] / group["nav"].iloc[0]
    ) * 100

    plt.plot(
        group["date"],
        group["growth"],
        label=fund["scheme_name"]
    )


# Plot NIFTY50 and NIFTY100
for index_name in ["NIFTY50", "NIFTY100"]:

    group = benchmark[
        (benchmark["index_name"] == index_name) &
        (benchmark["date"] >= start_3yr)
    ].sort_values("date").copy()

    if group.empty:
        print("Warning: Missing benchmark:", index_name)
        continue

    group["growth"] = (
        group["close_value"] /
        group["close_value"].iloc[0]
    ) * 100

    plt.plot(
        group["date"],
        group["growth"],
        label=index_name,
        linewidth=2
    )


plt.title(
    "Top 5 Mutual Funds vs NIFTY50 and NIFTY100 (3 Years)"
)

plt.xlabel("Date")
plt.ylabel("Growth of 100")

plt.legend(
    loc="best",
    fontsize=8
)

plt.grid(True, alpha=0.3)
plt.tight_layout()

plt.savefig(
    "benchmark_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# =====================================================
# 10. TRACKING ERROR
# =====================================================

print("\nCalculating tracking error...")

tracking_errors = []

for _, fund in top5.iterrows():

    group = nav[
        nav["amfi_code"] == fund["amfi_code"]
    ][["date", "daily_return"]].dropna()

    for index_name in ["NIFTY50", "NIFTY100"]:

        benchmark_data = benchmark[
            benchmark["index_name"] == index_name
        ][["date", "close_value"]].copy()

        benchmark_data = benchmark_data.sort_values("date")

        benchmark_data["benchmark_return"] = (
            benchmark_data["close_value"].pct_change()
        )

        merged = group.merge(
            benchmark_data[
                ["date", "benchmark_return"]
            ],
            on="date",
            how="inner"
        ).dropna()

        if len(merged) < 2:
            tracking_error = np.nan
        else:
            tracking_error = (
                merged["daily_return"] -
                merged["benchmark_return"]
            ).std() * np.sqrt(TRADING_DAYS)

        tracking_errors.append({

            "scheme_name": fund["scheme_name"],

            "benchmark": index_name,

            "tracking_error_pct": tracking_error * 100,

            "observations": len(merged)

        })


tracking_error_df = pd.DataFrame(tracking_errors)

tracking_error_df.to_csv(
    "tracking_error.csv",
    index=False
)

# =====================================================
# 11. FINAL VALIDATION
# =====================================================

print("\n========== FINAL VALIDATION ==========")

print("NAV schemes:", nav["amfi_code"].nunique())
print("Performance metric records:", len(metrics))
print("Alpha/Beta records:", len(alpha_beta))
print("Scorecard records:", len(scorecard))

print("\nFive-year CAGR availability:")
print(
    scorecard["CAGR_5yr_pct"].notna().sum(),
    "out of",
    len(scorecard),
    "funds"
)

print("\nTop 5 funds:")
print(
    scorecard[
        ["scheme_name", "Fund_Score"]
    ].head(5).to_string(index=False)
)

print("\nTracking error results:")
print(tracking_error_df.to_string(index=False))

# =====================================================
# 12. OUTPUT FILES
# =====================================================

print("\n========== GENERATED FILES ==========")

print("1. fund_scorecard.csv")
print("2. alpha_beta.csv")
print("3. tracking_error.csv")
print("4. benchmark_comparison.png")

print("\n========== COMPLETED ==========")

print("Latest NAV date:", latest_date.date())
print("Analytics processing completed successfully!")
