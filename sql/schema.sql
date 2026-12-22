
PRAGMA foreign_keys = ON;

-- 1. FUND DIMENSION
CREATE TABLE IF NOT EXISTS dim_fund (
    fund_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER UNIQUE,
    scheme_name TEXT,
    fund_house TEXT,
    category TEXT
);

-- 2. DATE DIMENSION
CREATE TABLE IF NOT EXISTS dim_date (
    date_key INTEGER PRIMARY KEY AUTOINCREMENT,
    full_date DATE UNIQUE,
    day INTEGER,
    month INTEGER,
    quarter INTEGER,
    year INTEGER
);

-- 3. NAV FACT TABLE
CREATE TABLE IF NOT EXISTS fact_nav (
    nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER,
    date DATE,
    nav REAL CHECK (nav > 0),
    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)
);

-- 4. TRANSACTION FACT TABLE
CREATE TABLE IF NOT EXISTS fact_transactions (
    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    investor_id TEXT,
    amfi_code INTEGER,
    transaction_date DATE,
    transaction_type TEXT,
    amount_inr REAL CHECK (amount_inr > 0),
    state TEXT,
    kyc_status TEXT,
    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)
);

-- 5. PERFORMANCE FACT TABLE
CREATE TABLE IF NOT EXISTS fact_performance (
    performance_id INTEGER PRIMARY KEY AUTOINCREMENT,
    amfi_code INTEGER,
    sortino_ratio FLOAT,
    std_dev_ann_pct FLOAT,
    max_drawdown_pct FLOAT,
    aum_crore BIGINT,
    expense_ratio_pct FLOAT,
    morningstar_rating INTEGER,
    risk_grade TEXT,
    expense_ratio_pct_anomaly BOOLEAN,
    return_1yr_pct_anomaly BOOLEAN,
    return_3yr_pct_anomaly BOOLEAN,
    return_5yr_pct_anomaly BOOLEAN,
    FOREIGN KEY (amfi_code)
        REFERENCES dim_fund(amfi_code)
);

-- 6. AUM FACT TABLE
CREATE TABLE IF NOT EXISTS fact_aum (
    aum_id INTEGER PRIMARY KEY AUTOINCREMENT,
    fund_house TEXT,
    aum REAL
);

-- Indexes for faster queries
CREATE INDEX IF NOT EXISTS idx_nav_date
ON fact_nav(date);

CREATE INDEX IF NOT EXISTS idx_transaction_date
ON fact_transactions(transaction_date);

CREATE INDEX IF NOT EXISTS idx_transaction_type
ON fact_transactions(transaction_type);
