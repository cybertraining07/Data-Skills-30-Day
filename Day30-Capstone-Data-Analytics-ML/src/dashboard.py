from pathlib import Path

import joblib
import pandas as pd
import plotly.express as px
import streamlit as st


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "customer_churn.csv"
MODEL_PATH = BASE_DIR / "models" / "best_customer_churn_model.joblib"
COMPARISON_PATH = BASE_DIR / "reports" / "model_comparison.csv"
IMPORTANCE_PATH = BASE_DIR / "reports" / "feature_importance.csv"


st.set_page_config(
    page_title="Customer Churn Intelligence",
    page_icon="📊",
    layout="wide",
)


@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_comparison():
    return pd.read_csv(COMPARISON_PATH)


@st.cache_data
def load_importance():
    return pd.read_csv(IMPORTANCE_PATH)


data = load_data()
model = load_model()
comparison = load_comparison()
importance = load_importance()


st.title("Customer Churn Prediction & Business Intelligence")
st.caption(
    "Day 30 Capstone | Data Analytics | Machine Learning | Business Intelligence"
)

st.divider()

total_customers = len(data)
churned = int(data["churn"].sum())
retained = total_customers - churned
churn_rate = churned / total_customers * 100
average_monthly_charges = data["monthly_charges"].mean()
revenue_at_risk = data.loc[
    data["churn"] == 1, "monthly_charges"
].sum()

st.subheader("Executive Business Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned:,}")
col3.metric("Churn Rate", f"{churn_rate:.2f}%")
col4.metric(
    "Average Monthly Charges",
    f"${average_monthly_charges:,.2f}",
)
col5.metric(
    "Monthly Revenue at Risk",
    f"${revenue_at_risk:,.2f}",
)

st.divider()

st.subheader("Customer Churn Analysis")

left, right = st.columns(2)

with left:
    churn_counts = (
        data["churn"]
        .map({0: "Retained", 1: "Churned"})
        .value_counts()
        .rename_axis("Customer Status")
        .reset_index(name="Customers")
    )

    figure = px.pie(
        churn_counts,
        names="Customer Status",
        values="Customers",
        title="Customer Retention vs Churn",
        hole=0.45,
    )

    st.plotly_chart(figure, use_container_width=True)

with right:
    contract_analysis = (
        data.groupby("contract")["churn"]
        .mean()
        .mul(100)
        .reset_index(name="Churn Rate")
    )

    figure = px.bar(
        contract_analysis,
        x="contract",
        y="Churn Rate",
        title="Churn Rate by Contract Type",
        text_auto=".2f",
    )

    st.plotly_chart(figure, use_container_width=True)

left, right = st.columns(2)

with left:
    service_analysis = (
        data.groupby("internet_service")["churn"]
        .mean()
        .mul(100)
        .reset_index(name="Churn Rate")
    )

    figure = px.bar(
        service_analysis,
        x="internet_service",
        y="Churn Rate",
        title="Churn Rate by Internet Service",
        text_auto=".2f",
    )

    st.plotly_chart(figure, use_container_width=True)

with right:
    tenure_analysis = data.copy()

    tenure_analysis["Tenure Group"] = pd.cut(
        tenure_analysis["tenure_months"],
        bins=[0, 12, 24, 48, 72],
        labels=["0-12", "13-24", "25-48", "49-72"],
    )

    tenure_summary = (
        tenure_analysis.groupby(
            "Tenure Group",
            observed=False,
        )["churn"]
        .mean()
        .mul(100)
        .reset_index(name="Churn Rate")
    )

    figure = px.bar(
        tenure_summary,
        x="Tenure Group",
        y="Churn Rate",
        title="Churn Rate by Customer Tenure",
        text_auto=".2f",
    )

    st.plotly_chart(figure, use_container_width=True)

st.divider()

st.subheader("Machine Learning Model Performance")

st.dataframe(
    comparison,
    use_container_width=True,
    hide_index=True,
)

best_model = comparison.sort_values(
    "roc_auc",
    ascending=False,
).iloc[0]

st.success(
    f"Selected Model: {best_model['model']} | "
    f"ROC-AUC: {best_model['roc_auc']:.4f}"
)

st.divider()

st.subheader("Customer Churn Feature Importance")

top_features = importance.head(15).sort_values(
    "coefficient"
)

figure = px.bar(
    top_features,
    x="coefficient",
    y="feature",
    orientation="h",
    color="effect",
    title="Top 15 Logistic Regression Predictors",
)

st.plotly_chart(figure, use_container_width=True)

st.divider()

st.subheader("Individual Customer Churn Prediction")

st.write(
    "Enter customer details to estimate the probability of churn."
)

with st.form("customer_prediction_form"):

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Age",
            min_value=18,
            max_value=100,
            value=35,
        )

        tenure = st.number_input(
            "Tenure (months)",
            min_value=1,
            max_value=72,
            value=12,
        )

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"],
        )

        internet = st.selectbox(
            "Internet Service",
            ["Fiber optic", "DSL", "No internet"],
        )

    with col2:
        payment = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Credit card",
                "Bank transfer",
                "Mailed check",
            ],
        )

        tickets = st.number_input(
            "Support Tickets",
            min_value=0,
            max_value=30,
            value=2,
        )

        monthly = st.number_input(
            "Monthly Charges ($)",
            min_value=20.0,
            max_value=120.0,
            value=75.0,
        )

        paperless = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"],
        )

    with col3:
        dependents = st.selectbox(
            "Has Dependents?",
            ["Yes", "No"],
        )

        st.caption(
            "Total charges are estimated from monthly charges "
            "and customer tenure."
        )

    submitted = st.form_submit_button(
        "Predict Customer Churn",
        use_container_width=True,
    )

if submitted:

    total = round(monthly * tenure, 2)

    customer = pd.DataFrame([{
        "age": age,
        "tenure_months": tenure,
        "contract": contract,
        "internet_service": internet,
        "payment_method": payment,
        "support_tickets": tickets,
        "monthly_charges": monthly,
        "total_charges": total,
        "paperless_billing": paperless,
        "dependents": dependents,
    }])

    probability = model.predict_proba(customer)[0][1]
    prediction = model.predict(customer)[0]

    st.subheader("Prediction Result")

    col1, col2 = st.columns(2)

    col1.metric(
        "Estimated Churn Probability",
        f"{probability * 100:.2f}%",
    )

    col2.metric(
        "Predicted Customer Status",
        "Likely to Churn" if prediction == 1 else "Likely to Stay",
    )

    if prediction == 1:
        st.warning(
            "This customer is classified as at risk of churn. "
            "Consider reviewing their service experience and "
            "retention options."
        )
    else:
        st.success(
            "This customer is classified as likely to remain."
        )

st.divider()

st.subheader("Business Recommendations")

st.markdown("""
1. **Contract Retention:** Investigate incentives for month-to-month customers to consider longer-term contracts.
2. **Customer Support:** Review repeated support tickets and improve issue resolution.
3. **Payment Experience:** Investigate customer experience differences across payment methods.
4. **Customer Loyalty:** Develop retention programs for newer customers.
5. **Revenue Protection:** Prioritize customer retention activities using predicted churn risk.
""")

st.caption(
    "Educational capstone using synthetic customer data. "
    "Model predictions are estimates, not guarantees of customer behavior."
)