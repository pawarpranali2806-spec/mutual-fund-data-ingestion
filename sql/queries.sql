-- 1. Top 5 fund houses by AUM
SELECT fund_house, SUM(aum) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT strftime('%Y-%m', date) AS month,
       ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;


-- 3. Monthly SIP inflows and YoY growth
SELECT month, sip_inflow_crore, yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- 4. Transactions by state
SELECT state, COUNT(*) AS total_transactions,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Funds with expense ratio below 1%
SELECT amfi_code, expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;


-- 6. Transactions by transaction type
SELECT transaction_type, COUNT(*) AS total_transactions,
       SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY transaction_type;


-- 7. KYC status distribution
SELECT kyc_status, COUNT(*) AS total_investors
FROM fact_transactions
GROUP BY kyc_status;


-- 8. Average NAV by fund
SELECT amfi_code, ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY amfi_code
ORDER BY average_nav DESC;


-- 9. Monthly industry folio growth
SELECT month, total_folios_crore,
       equity_folios_crore, debt_folios_crore
FROM industry_folio_count
ORDER BY month;


-- 10. Top 10 funds by 5-year returns
SELECT amfi_code, scheme_name, return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;