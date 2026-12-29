-- Customer Churn Analysis: analytical SQL queries
-- Table: customer_churn (loaded from data/customer_churn.csv)
-- churn is 'Yes' / 'No'. Queries use standard SQL (SQLite / MySQL / PostgreSQL).

-- Q1: Overall churn rate and customer counts
SELECT
    COUNT(*)                                        AS total_customers,
    SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END)  AS churned_customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 2) AS churn_rate_pct
FROM customer_churn;

-- Q2: Churn rate by contract type
SELECT
    contract_type,
    COUNT(*)                                        AS customers,
    SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END)  AS churned,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 2) AS churn_rate_pct
FROM customer_churn
GROUP BY contract_type
ORDER BY churn_rate_pct DESC;

-- Q3: Churn rate by tenure band
SELECT
    CASE
        WHEN tenure_months <= 12 THEN '0-12 months'
        WHEN tenure_months <= 24 THEN '13-24 months'
        WHEN tenure_months <= 48 THEN '25-48 months'
        ELSE '49-72 months'
    END AS tenure_band,
    COUNT(*)                                        AS customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 2) AS churn_rate_pct
FROM customer_churn
GROUP BY tenure_band
ORDER BY MIN(tenure_months);

-- Q4: Average monthly charges and tenure, churned vs retained
SELECT
    churn,
    COUNT(*)                          AS customers,
    ROUND(AVG(monthly_charges), 2)    AS avg_monthly_charges,
    ROUND(AVG(tenure_months), 1)      AS avg_tenure_months,
    ROUND(AVG(total_charges), 2)      AS avg_total_charges
FROM customer_churn
GROUP BY churn;

-- Q5: Churn rate by monthly-charges band
SELECT
    CASE
        WHEN monthly_charges <= 40 THEN '<= $40'
        WHEN monthly_charges <= 70 THEN '$41-70'
        WHEN monthly_charges <= 90 THEN '$71-90'
        ELSE '> $90'
    END AS charges_band,
    COUNT(*)                                        AS customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 2) AS churn_rate_pct
FROM customer_churn
GROUP BY charges_band
ORDER BY MIN(monthly_charges);

-- Q6: Monthly revenue at risk and highest-risk segment
-- (month-to-month customers in their first year)
SELECT
    ROUND(SUM(monthly_charges), 2) AS monthly_revenue_at_risk
FROM customer_churn
WHERE churn = 'Yes';

SELECT
    COUNT(*)                                        AS high_risk_customers,
    ROUND(100.0 * AVG(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END), 2) AS churn_rate_pct,
    ROUND(SUM(CASE WHEN churn = 'Yes' THEN monthly_charges ELSE 0 END), 2) AS revenue_at_risk
FROM customer_churn
WHERE contract_type = 'Month-to-month'
  AND tenure_months <= 12;
