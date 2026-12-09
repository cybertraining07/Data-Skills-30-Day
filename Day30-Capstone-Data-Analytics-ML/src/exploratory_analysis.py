from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "customer_churn.csv"
REPORT_DIR = BASE_DIR / "reports"

sns.set_theme(style="whitegrid")


def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

    return pd.read_csv(DATA_PATH)


def calculate_kpis(data):
    total_customers = len(data)
    churned = int(data["churn"].sum())
    retained = total_customers - churned

    churn_rate = churned / total_customers * 100
    average_monthly_charges = data["monthly_charges"].mean()

    monthly_revenue_at_risk = data.loc[
        data["churn"] == 1, "monthly_charges"
    ].sum()

    return {
        "total_customers": total_customers,
        "churned_customers": churned,
        "retained_customers": retained,
        "churn_rate_percent": round(churn_rate, 2),
        "retention_rate_percent": round(
            retained / total_customers * 100, 2
        ),
        "average_monthly_charges": round(
            average_monthly_charges, 2
        ),
        "monthly_revenue_at_risk": round(
            monthly_revenue_at_risk, 2
        ),
    }


def save_visualizations(data):
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Customer churn distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(data=data, x="churn")
    plt.title("Customer Churn Distribution")
    plt.xlabel("Churn (0 = Retained, 1 = Churned)")
    plt.ylabel("Number of Customers")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "churn_distribution.png", dpi=150)
    plt.close()

    # 2. Churn rate by contract type
    contract_churn = (
        data.groupby("contract")["churn"]
        .mean()
        .mul(100)
        .reset_index(name="churn_rate")
    )

    plt.figure(figsize=(9, 5))
    sns.barplot(
        data=contract_churn,
        x="contract",
        y="churn_rate",
    )
    plt.title("Customer Churn Rate by Contract Type")
    plt.xlabel("Contract Type")
    plt.ylabel("Churn Rate (%)")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "churn_by_contract.png", dpi=150)
    plt.close()

    # 3. Churn rate by internet service
    service_churn = (
        data.groupby("internet_service")["churn"]
        .mean()
        .mul(100)
        .reset_index(name="churn_rate")
    )

    plt.figure(figsize=(9, 5))
    sns.barplot(
        data=service_churn,
        x="internet_service",
        y="churn_rate",
    )
    plt.title("Customer Churn Rate by Internet Service")
    plt.xlabel("Internet Service")
    plt.ylabel("Churn Rate (%)")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "churn_by_internet_service.png", dpi=150)
    plt.close()

    # 4. Monthly charges distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(
        data=data,
        x="monthly_charges",
        hue="churn",
        bins=30,
        kde=True,
        element="step",
    )
    plt.title("Monthly Charges Distribution by Churn Status")
    plt.xlabel("Monthly Charges")
    plt.ylabel("Customer Count")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "monthly_charges_distribution.png", dpi=150)
    plt.close()

    # 5. Churn rate by customer tenure group
    data = data.copy()

    data["tenure_group"] = pd.cut(
        data["tenure_months"],
        bins=[0, 12, 24, 48, 72],
        labels=["0-12 months", "13-24 months", "25-48 months", "49-72 months"],
    )

    tenure_churn = (
        data.groupby("tenure_group", observed=False)["churn"]
        .mean()
        .mul(100)
        .reset_index(name="churn_rate")
    )

    plt.figure(figsize=(9, 5))
    sns.barplot(
        data=tenure_churn,
        x="tenure_group",
        y="churn_rate",
    )
    plt.title("Customer Churn Rate by Tenure")
    plt.xlabel("Customer Tenure")
    plt.ylabel("Churn Rate (%)")
    plt.tight_layout()
    plt.savefig(REPORT_DIR / "churn_by_tenure.png", dpi=150)
    plt.close()


def run_analysis():
    data = load_data()
    kpis = calculate_kpis(data)

    print("\nCUSTOMER CHURN — EXPLORATORY DATA ANALYSIS")
    print("=" * 55)

    for metric, value in kpis.items():
        print(f"{metric.replace('_', ' ').title()}: {value}")

    print("\nCHURN RATE BY CONTRACT")
    print(
        (data.groupby("contract")["churn"].mean() * 100)
        .round(2)
        .to_string()
    )

    print("\nCHURN RATE BY INTERNET SERVICE")
    print(
        (data.groupby("internet_service")["churn"].mean() * 100)
        .round(2)
        .to_string()
    )

    save_visualizations(data)

    print("\nEDA COMPLETED SUCCESSFULLY")
    print(f"Visualizations saved in: {REPORT_DIR}")


if __name__ == "__main__":
    run_analysis()