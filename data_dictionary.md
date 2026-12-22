# Mutual Fund Data Dictionary

## Project: Mutual Fund Data Ingestion

This document describes the cleaned datasets used in the project.

## fund_master

Total Records: 40

| Column | Data Type | Description |
|---|---|---|
| amfi_code | int64 | Amfi Code |
| fund_house | str | Fund House |
| scheme_name | str | Scheme Name |
| category | str | Category |
| sub_category | str | Sub Category |
| plan | str | Plan |
| launch_date | str | Launch Date |
| benchmark | str | Benchmark |
| expense_ratio_pct | float64 | Expense Ratio Pct |
| exit_load_pct | float64 | Exit Load Pct |
| min_sip_amount | int64 | Min Sip Amount |
| min_lumpsum_amount | int64 | Min Lumpsum Amount |
| fund_manager | str | Fund Manager |
| risk_category | str | Risk Category |
| sebi_category_code | str | Sebi Category Code |

## nav_history

Total Records: 46000

| Column | Data Type | Description |
|---|---|---|
| amfi_code | int64 | Amfi Code |
| date | str | Date |
| nav | float64 | Nav |

## aum_by_fund_house

Total Records: 90

| Column | Data Type | Description |
|---|---|---|
| date | str | Date |
| fund_house | str | Fund House |
| aum_lakh_crore | float64 | Aum Lakh Crore |
| aum_crore | int64 | Aum Crore |
| num_schemes | int64 | Num Schemes |

## monthly_sip_inflows

Total Records: 48

| Column | Data Type | Description |
|---|---|---|
| month | str | Month |
| sip_inflow_crore | int64 | Sip Inflow Crore |
| active_sip_accounts_crore | float64 | Active Sip Accounts Crore |
| new_sip_accounts_lakh | float64 | New Sip Accounts Lakh |
| sip_aum_lakh_crore | float64 | Sip Aum Lakh Crore |
| yoy_growth_pct | float64 | Yoy Growth Pct |

## category_inflows

Total Records: 144

| Column | Data Type | Description |
|---|---|---|
| month | str | Month |
| category | str | Category |
| net_inflow_crore | float64 | Net Inflow Crore |

## industry_folio_count

Total Records: 21

| Column | Data Type | Description |
|---|---|---|
| month | str | Month |
| total_folios_crore | float64 | Total Folios Crore |
| equity_folios_crore | float64 | Equity Folios Crore |
| debt_folios_crore | float64 | Debt Folios Crore |
| hybrid_folios_crore | float64 | Hybrid Folios Crore |
| others_folios_crore | float64 | Others Folios Crore |

## scheme_performance

Total Records: 40

| Column | Data Type | Description |
|---|---|---|
| amfi_code | int64 | Amfi Code |
| scheme_name | str | Scheme Name |
| fund_house | str | Fund House |
| category | str | Category |
| plan | str | Plan |
| return_1yr_pct | float64 | Return 1Yr Pct |
| return_3yr_pct | float64 | Return 3Yr Pct |
| return_5yr_pct | float64 | Return 5Yr Pct |
| benchmark_3yr_pct | float64 | Benchmark 3Yr Pct |
| alpha | float64 | Alpha |
| beta | float64 | Beta |
| sharpe_ratio | float64 | Sharpe Ratio |
| sortino_ratio | float64 | Sortino Ratio |
| std_dev_ann_pct | float64 | Std Dev Ann Pct |
| max_drawdown_pct | float64 | Max Drawdown Pct |
| aum_crore | int64 | Aum Crore |
| expense_ratio_pct | float64 | Expense Ratio Pct |
| morningstar_rating | int64 | Morningstar Rating |
| risk_grade | str | Risk Grade |
| expense_ratio_pct_anomaly | bool | Expense Ratio Pct Anomaly |
| return_1yr_pct_anomaly | bool | Return 1Yr Pct Anomaly |
| return_3yr_pct_anomaly | bool | Return 3Yr Pct Anomaly |
| return_5yr_pct_anomaly | bool | Return 5Yr Pct Anomaly |

## investor_transactions

Total Records: 32778

| Column | Data Type | Description |
|---|---|---|
| investor_id | str | Investor Id |
| transaction_date | str | Transaction Date |
| amfi_code | int64 | Amfi Code |
| transaction_type | str | Transaction Type |
| amount_inr | int64 | Amount Inr |
| state | str | State |
| city | str | City |
| city_tier | str | City Tier |
| age_group | str | Age Group |
| gender | str | Gender |
| annual_income_lakh | float64 | Annual Income Lakh |
| payment_mode | str | Payment Mode |
| kyc_status | str | Kyc Status |

## portfolio_holdings

Total Records: 322

| Column | Data Type | Description |
|---|---|---|
| amfi_code | int64 | Amfi Code |
| stock_symbol | str | Stock Symbol |
| stock_name | str | Stock Name |
| sector | str | Sector |
| weight_pct | float64 | Weight Pct |
| market_value_cr | float64 | Market Value Cr |
| current_price_inr | float64 | Current Price Inr |
| portfolio_date | str | Portfolio Date |

## benchmark_indices

Total Records: 8050

| Column | Data Type | Description |
|---|---|---|
| date | str | Date |
| index_name | float64 | Index Name |
| close_value | float64 | Close Value |

