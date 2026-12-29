"""Customer Churn Analysis.

Reads data/customer_churn.csv (synthetic dataset, seed 42), computes churn
KPIs overall and by contract type, tenure band and monthly-charges band,
and writes:
  - reports/kpis.json
  - reports/summary.csv
  - visualizations/churn_by_contract.png
  - visualizations/churn_by_tenure.png

Run from the project root:  python src/analysis.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
NAVY, TEAL, ORANGE = "#1F4E79", "#2A9D8F", "#E76F51"


def segment_stats(df: pd.DataFrame, column: str) -> dict:
    """Customers, churned count and churn rate (%) for each value of a column."""
    grouped = df.groupby(column, observed=True)["churned"].agg(["count", "sum"])
    return {
        str(name): {
            "customers": int(row["count"]),
            "churned": int(row["sum"]),
            "churn_rate_pct": round(100 * row["sum"] / row["count"], 2),
        }
        for name, row in grouped.iterrows()
    }


def main() -> None:
    df = pd.read_csv(ROOT / "data" / "customer_churn.csv")
    df["churned"] = (df["churn"] == "Yes").astype(int)

    df["tenure_band"] = pd.cut(
        df["tenure_months"],
        bins=[0, 12, 24, 48, 72],
        labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"],
    )
    df["charges_band"] = pd.cut(
        df["monthly_charges"],
        bins=[0, 40, 70, 90, 1000],
        labels=["<= $40", "$41-70", "$71-90", "> $90"],
    )

    churned = df[df["churned"] == 1]
    retained = df[df["churned"] == 0]

    by_contract = segment_stats(df, "contract_type")
    by_tenure = segment_stats(df, "tenure_band")
    by_charges = segment_stats(df, "charges_band")
    by_internet = segment_stats(df, "internet_service")
    by_payment = segment_stats(df, "payment_method")

    kpis = {
        "total_customers": int(len(df)),
        "churned_customers": int(df["churned"].sum()),
        "retained_customers": int(len(retained)),
        "churn_rate_pct": round(100 * df["churned"].mean(), 2),
        "avg_monthly_charges_churned": round(churned["monthly_charges"].mean(), 2),
        "avg_monthly_charges_retained": round(retained["monthly_charges"].mean(), 2),
        "avg_tenure_months_churned": round(churned["tenure_months"].mean(), 1),
        "avg_tenure_months_retained": round(retained["tenure_months"].mean(), 1),
        "monthly_revenue_at_risk": round(churned["monthly_charges"].sum(), 2),
        "churn_by_contract": by_contract,
        "churn_by_tenure_band": by_tenure,
        "churn_by_charges_band": by_charges,
        "churn_by_internet_service": by_internet,
        "churn_by_payment_method": by_payment,
    }

    (ROOT / "reports").mkdir(exist_ok=True)
    (ROOT / "visualizations").mkdir(exist_ok=True)
    with open(ROOT / "reports" / "kpis.json", "w") as f:
        json.dump(kpis, f, indent=2)

    rows = []
    for segment_type, stats in [
        ("contract_type", by_contract),
        ("tenure_band", by_tenure),
        ("charges_band", by_charges),
        ("internet_service", by_internet),
        ("payment_method", by_payment),
    ]:
        for value, s in stats.items():
            rows.append({"segment_type": segment_type, "segment_value": value, **s})
    pd.DataFrame(rows).to_csv(ROOT / "reports" / "summary.csv", index=False)

    # Chart 1: churn rate by contract type
    order = ["Month-to-month", "One year", "Two year"]
    rates = [by_contract[c]["churn_rate_pct"] for c in order]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(order, rates, color=[ORANGE, TEAL, NAVY])
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_ylabel("Churn rate (%)")
    ax.set_title("Churn Rate by Contract Type")
    ax.set_ylim(0, max(rates) * 1.2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "visualizations" / "churn_by_contract.png", dpi=150)
    plt.close(fig)

    # Chart 2: churn rate by tenure band
    bands = ["0-12 months", "13-24 months", "25-48 months", "49-72 months"]
    rates = [by_tenure[b]["churn_rate_pct"] for b in bands]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(bands, rates, marker="o", color=NAVY, linewidth=2.5)
    ax.fill_between(bands, rates, alpha=0.15, color=TEAL)
    for x, y in zip(bands, rates):
        ax.annotate(f"{y:.1f}%", (x, y), textcoords="offset points", xytext=(0, 8), ha="center")
    ax.set_ylabel("Churn rate (%)")
    ax.set_xlabel("Tenure band")
    ax.set_title("Churn Rate Falls as Tenure Increases")
    ax.set_ylim(0, max(rates) * 1.25)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "visualizations" / "churn_by_tenure.png", dpi=150)
    plt.close(fig)

    print(json.dumps(kpis, indent=2))
    print("Wrote reports/kpis.json, reports/summary.csv and 2 charts.")


if __name__ == "__main__":
    main()
