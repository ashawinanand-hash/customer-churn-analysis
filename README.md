# Customer Churn Analysis

**Live demo:** _Coming soon — GitHub Pages link will be added after deployment._

A data analytics project by **Ashwin** (ABES B.Tech 2nd Year) that analyses why telecom customers churn, which segments are most at risk, and how much monthly revenue is exposed.

## Problem Statement

Customer churn directly reduces recurring revenue, and acquiring a new customer costs far more than retaining an existing one. This project identifies the customer segments with the highest churn — by contract type, tenure, monthly charges, internet service and payment method — so retention offers can be targeted where they matter most.

## Key Findings (KPIs)

Computed by `src/analysis.py` from `data/customer_churn.csv` and stored in `reports/kpis.json`:

| KPI | Value |
|---|---|
| Total customers | 4,000 |
| Churned customers | 1,066 |
| Retained customers | 2,934 |
| **Overall churn rate** | **26.65%** |
| Avg monthly charges — churned | $71.86 |
| Avg monthly charges — retained | $59.72 |
| Avg tenure — churned | 18.0 months |
| Avg tenure — retained | 30.0 months |
| Monthly revenue at risk (churned customers) | $76,607.26 |

### Churn by segment

| Segment | Churn rate |
|---|---|
| Month-to-month contract | 35.54% |
| One-year contract | 16.59% |
| Two-year contract | 14.84% |
| Tenure 0–12 months | 37.76% |
| Tenure 49–72 months | 10.28% |
| Monthly charges ≤ $40 | 14.29% |
| Monthly charges > $90 | 41.33% |
| Fiber optic internet | 36.52% |
| Electronic check payment | 32.85% |

**Insights:** Month-to-month customers churn at more than twice the rate of contracted customers; churn falls steadily as tenure increases; and customers paying over $90/month churn at 41.33%. Retention effort should focus on new, month-to-month, high-bill customers — for example with contract-upgrade discounts in the first year.

## Tech Stack

- **Python** (pandas, matplotlib) — data analysis and charts
- **SQL** — analytical queries in `sql/queries.sql`
- **HTML / CSS / JavaScript + Chart.js** — interactive dashboard (`index.html`), deployed on GitHub Pages

## Project Structure

```
customer-churn-analysis/
├── index.html                  # Interactive dashboard (GitHub Pages)
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── customer_churn.csv      # Synthetic dataset, 4,000 rows
├── src/
│   └── analysis.py             # KPI computation + charts
├── reports/
│   ├── kpis.json               # Generated KPIs
│   └── summary.csv             # Generated segment summary
├── visualizations/
│   ├── churn_by_contract.png
│   └── churn_by_tenure.png
└── sql/
    └── queries.sql             # Analytical SQL queries
```

## How to Run

```bash
pip install -r requirements.txt
python src/analysis.py
```

This regenerates `reports/kpis.json`, `reports/summary.csv` and both charts in `visualizations/`. To view the dashboard locally, open `index.html` in a browser.

## Data Note

The dataset is **synthetic**, generated with a fixed seed (42) for academic purposes — 4,000 customers with columns `customer_id, gender, age, tenure_months, contract_type, internet_service, payment_method, monthly_charges, total_charges, churn`. Churn probability was modelled to depend on contract type, tenure, charges, service and payment method, so the findings demonstrate method and interpretation rather than real-world market benchmarks.
