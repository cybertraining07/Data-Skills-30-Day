
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from day14_analysis import (
    load_sales_data,
    calculate_kpis,
    monthly_performance,
    regional_performance,
    category_performance,
    product_performance,
    segment_performance,
    channel_performance,
    daily_performance,
    generate_business_insights,
)


st.set_page_config(
    page_title="Day 14 | Business Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("📊 Business Intelligence Dashboard")
st.caption("Interactive Sales Performance and Business Analytics")

DATA_PATH = Path("data/daily_sales_transactions.csv")


@st.cache_data
def get_data():
    return load_sales_data(DATA_PATH)


try:
    df = get_data()
except Exception as error:
    st.error(f"Unable to load sales data: {error}")
    st.stop()


# -----------------------------
# SIDEBAR FILTERS
# -----------------------------

st.sidebar.header("Dashboard Filters")

min_date = df["Order_Date"].min().date()
max_date = df["Order_Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Order date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date, end_date = min_date, max_date

regions = sorted(df["Region"].unique())
categories = sorted(df["Category"].unique())
segments = sorted(df["Segment"].unique())

selected_regions = st.sidebar.multiselect(
    "Regions",
    regions,
    default=regions,
)

selected_categories = st.sidebar.multiselect(
    "Product categories",
    categories,
    default=categories,
)

selected_segments = st.sidebar.multiselect(
    "Customer segments",
    segments,
    default=segments,
)

# Apply all filters.
filtered_df = df[
    (df["Order_Date"].dt.date >= start_date)
    & (df["Order_Date"].dt.date <= end_date)
    & (df["Region"].isin(selected_regions))
    & (df["Category"].isin(selected_categories))
    & (df["Segment"].isin(selected_segments))
].copy()


# -----------------------------
# FILTER SUMMARY
# -----------------------------

st.subheader("Sales Performance Overview")

st.write(
    f"Showing **{len(filtered_df):,} transactions** "
    f"from {start_date} to {end_date}."
)

if filtered_df.empty:
    st.warning("No transactions match the selected filters.")
    st.stop()


# -----------------------------
# KPI CARDS
# -----------------------------

kpis = calculate_kpis(filtered_df)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    f"${kpis['total_sales']:,.2f}",
)

col2.metric(
    "Total Profit",
    f"${kpis['total_profit']:,.2f}",
)

col3.metric(
    "Total Orders",
    f"{kpis['total_orders']:,}",
)

col4.metric(
    "Profit Margin",
    f"{kpis['profit_margin']:.2f}%",
)

st.divider()


# -----------------------------
# DAILY AND MONTHLY TRENDS
# -----------------------------

st.subheader("Revenue and Profit Trends")

monthly_df = monthly_performance(filtered_df)

trend_col1, trend_col2 = st.columns(2)

with trend_col1:
    fig = px.line(
        monthly_df,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend",
        labels={"Sales": "Revenue ($)", "Month": "Month"},
    )
    fig.update_layout(hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

with trend_col2:
    fig = px.bar(
        monthly_df,
        x="Month",
        y="Profit",
        title="Monthly Profit",
        labels={"Profit": "Profit ($)", "Month": "Month"},
    )
    st.plotly_chart(fig, use_container_width=True)


# -----------------------------
# DAILY SALES
# -----------------------------

daily_df = daily_performance(filtered_df)

fig = px.line(
    daily_df,
    x="Order_Date",
    y="Sales",
    title="Daily Revenue Performance",
    labels={"Order_Date": "Date", "Sales": "Revenue ($)"},
)
st.plotly_chart(fig, use_container_width=True)

st.divider()


# -----------------------------
# REGIONAL PERFORMANCE
# -----------------------------

st.subheader("Regional Performance")

region_df = regional_performance(filtered_df)

region_col1, region_col2 = st.columns(2)

with region_col1:
    fig = px.bar(
        region_df,
        x="Region",
        y="Sales",
        color="Region",
        title="Revenue by Region",
        labels={"Sales": "Revenue ($)"},
    )
    st.plotly_chart(fig, use_container_width=True)

with region_col2:
    fig = px.pie(
        region_df,
        names="Region",
        values="Sales",
        title="Revenue Share by Region",
        hole=0.4,
    )
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    region_df.style.format({
        "Sales": "${:,.2f}",
        "Profit": "${:,.2f}",
    }),
    use_container_width=True,
    hide_index=True,
)

st.divider()


# -----------------------------
# CATEGORY PERFORMANCE
# -----------------------------

st.subheader("Product Category Analysis")

category_df = category_performance(filtered_df)

category_col1, category_col2 = st.columns(2)

with category_col1:
    fig = px.bar(
        category_df,
        x="Category",
        y="Sales",
        color="Category",
        title="Revenue by Product Category",
    )
    st.plotly_chart(fig, use_container_width=True)

with category_col2:
    fig = px.bar(
        category_df,
        x="Category",
        y="Profit_Margin",
        color="Category",
        title="Profit Margin by Category",
        labels={"Profit_Margin": "Profit Margin (%)"},
    )
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    category_df.style.format({
        "Sales": "${:,.2f}",
        "Profit": "${:,.2f}",
        "Profit_Margin": "{:.2f}%",
    }),
    use_container_width=True,
    hide_index=True,
)

st.divider()


# -----------------------------
# TOP PRODUCTS
# -----------------------------

st.subheader("Top 10 Products by Revenue")

product_df = product_performance(filtered_df).head(10)

fig = px.bar(
    product_df.sort_values("Sales"),
    x="Sales",
    y="Product",
    color="Category",
    orientation="h",
    title="Top 10 Products",
    labels={"Sales": "Revenue ($)"},
)
st.plotly_chart(fig, use_container_width=True)


# -----------------------------
# CUSTOMER SEGMENTS
# -----------------------------

st.subheader("Customer Segment Analysis")

segment_df = segment_performance(filtered_df)

fig = px.bar(
    segment_df,
    x="Segment",
    y="Sales",
    color="Segment",
    title="Revenue by Customer Segment",
)
st.plotly_chart(fig, use_container_width=True)


# -----------------------------
# SALES CHANNELS
# -----------------------------

st.subheader("Sales Channel Analysis")

channel_df = channel_performance(filtered_df)

channel_col1, channel_col2 = st.columns(2)

with channel_col1:
    fig = px.pie(
        channel_df,
        names="Sales_Channel",
        values="Sales",
        title="Revenue by Sales Channel",
        hole=0.4,
    )
    st.plotly_chart(fig, use_container_width=True)

with channel_col2:
    fig = px.bar(
        channel_df,
        x="Sales_Channel",
        y="Profit",
        color="Sales_Channel",
        title="Profit by Sales Channel",
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()


# -----------------------------
# AUTOMATED BUSINESS INSIGHTS
# -----------------------------

st.subheader("Business Insights")

for insight in generate_business_insights(filtered_df):
    st.markdown(f"- {insight}")


# -----------------------------
# TRANSACTION DATA
# -----------------------------

st.subheader("Filtered Transaction Details")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True,
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Transactions (CSV)",
    data=csv_data,
    file_name="day14_filtered_sales.csv",
    mime="text/csv",
)

st.caption(
    "Day 14 Business Intelligence Dashboard | "
    "30-Day Data Skills Training | Simulated sales data"
)
