
from pathlib import Path
import base64
import html

import pandas as pd


DATA_FILE = Path("data/retail_business_performance.csv")
CHART_DIR = Path("charts")
REPORT_DIR = Path("reports")
REPORT_FILE = REPORT_DIR / "Day15_Executive_Storytelling_Report.html"


def load_data():
    """Load and validate the retail transaction dataset."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_FILE}")

    df = pd.read_csv(DATA_FILE, parse_dates=["Order_Date"])

    if df.empty:
        raise ValueError("The dataset contains no records.")

    return df


def calculate_metrics(df):
    """Calculate executive KPIs and business performance summaries."""
    total_revenue = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order_ID"].nunique()
    total_quantity = df["Quantity"].sum()

    average_order_value = total_revenue / total_orders
    profit_margin = total_profit / total_revenue * 100
    average_discount = df["Discount"].mean() * 100

    yearly = (
        df.groupby("Year")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .reset_index()
    )

    regional = (
        df.groupby("Region")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .sort_values("Revenue", ascending=False)
        .reset_index()
    )

    category = (
        df.groupby("Category")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    category["Revenue_Share"] = (
        category["Sales"] / total_revenue * 100
    )

    products = (
        df.groupby("Product")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Orders=("Order_ID", "nunique"),
        )
        .sort_values("Revenue", ascending=False)
        .head(5)
        .reset_index()
    )

    segments = (
        df.groupby("Segment")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )

    segments["Revenue_Share"] = (
        segments["Sales"] / total_revenue * 100
    )

    discount = (
        df.groupby("Discount")
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
        )
        .reset_index()
    )

    discount["Profit_Margin"] = (
        discount["Profit"] / discount["Revenue"] * 100
    )

    monthly = (
        df.groupby(pd.Grouper(key="Order_Date", freq="MS"))
        .agg(
            Revenue=("Sales", "sum"),
            Profit=("Profit", "sum"),
        )
        .reset_index()
    )

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "average_order_value": average_order_value,
        "profit_margin": profit_margin,
        "average_discount": average_discount,
        "yearly": yearly,
        "regional": regional,
        "category": category,
        "products": products,
        "segments": segments,
        "discount": discount,
        "monthly": monthly,
    }


def format_currency(value):
    return f"${value:,.2f}"


def dataframe_to_html(df, currency_columns=None, percentage_columns=None):
    """Convert a DataFrame into a formatted HTML table."""
    display_df = df.copy()

    currency_columns = currency_columns or []
    percentage_columns = percentage_columns or []

    for column in currency_columns:
        if column in display_df.columns:
            display_df[column] = display_df[column].map(format_currency)

    for column in percentage_columns:
        if column in display_df.columns:
            display_df[column] = display_df[column].map(
                lambda value: f"{value:.2f}%"
            )

    return display_df.to_html(
        index=False,
        border=0,
        classes="data-table",
        escape=True,
    )


def image_to_base64(filename):
    """Embed a chart image directly inside the HTML report."""
    image_path = CHART_DIR / filename

    if not image_path.exists():
        return None

    encoded = base64.b64encode(image_path.read_bytes()).decode("utf-8")
    return f"data:image/png;base64,{encoded}"


def chart_section(filename, title, description):
    """Build an HTML chart section with an embedded image."""
    image_data = image_to_base64(filename)

    if image_data is None:
        return f"""
        <section class="chart-card">
            <h3>{html.escape(title)}</h3>
            <p class="warning">Chart unavailable: {html.escape(filename)}</p>
        </section>
        """

    return f"""
    <section class="chart-card">
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(description)}</p>
        <img src="{image_data}" alt="{html.escape(title)}">
    </section>
    """


def build_report(df, metrics):
    """Build the complete executive storytelling report."""
    total_revenue = metrics["total_revenue"]
    total_profit = metrics["total_profit"]
    profit_margin = metrics["profit_margin"]

    yearly = metrics["yearly"]
    regional = metrics["regional"]
    category = metrics["category"]
    products = metrics["products"]
    segments = metrics["segments"]
    discount = metrics["discount"]
    monthly = metrics["monthly"]

    leading_region = regional.iloc[0]
    leading_category = category.iloc[0]
    leading_product = products.iloc[0]
    leading_segment = segments.iloc[0]
    best_discount = discount.loc[
        discount["Profit_Margin"].idxmax()
    ]

    if len(yearly) >= 2:
        previous_year = yearly.iloc[-2]
        latest_year = yearly.iloc[-1]

        revenue_change = (
            (latest_year["Revenue"] - previous_year["Revenue"])
            / previous_year["Revenue"] * 100
        )

        growth_text = (
            f"Revenue changed by {revenue_change:.2f}% "
            f"from {int(previous_year['Year'])} "
            f"to {int(latest_year['Year'])}."
        )
    else:
        growth_text = "Not enough yearly data to calculate annual growth."

    technology_share = (
        category.loc[
            category["Category"] == "Technology",
            "Revenue_Share"
        ].iloc[0]
        if (category["Category"] == "Technology").any()
        else None
    )

    if technology_share is not None:
        technology_insight = (
            f"Technology generated {technology_share:.2f}% "
            "of total revenue, making it the leading category."
        )
    else:
        technology_insight = (
            f"{leading_category['Category']} was the leading "
            "revenue category."
        )

    discount_insight = (
        f"The {best_discount['Discount'] * 100:.0f}% discount group "
        f"recorded the highest observed profit margin at "
        f"{best_discount['Profit_Margin']:.2f}%."
    )

    insights = [
        f"Total revenue reached {format_currency(total_revenue)}.",
        f"Total profit reached {format_currency(total_profit)}.",
        f"The overall profit margin was {profit_margin:.2f}%.",
        f"{leading_region['Region']} was the highest-revenue region.",
        technology_insight,
        f"{leading_product['Product']} was the highest-revenue product.",
        f"{leading_segment['Segment']} was the largest customer segment.",
        discount_insight,
        growth_text,
    ]

    recommendations = [
        (
            "Protect the technology category",
            "Technology contributes the largest share of revenue. "
            "Monitor product availability, customer demand, and "
            "profitability to protect this important revenue stream."
        ),
        (
            "Investigate regional opportunities",
            f"{leading_region['Region']} leads regional revenue. "
            "Compare its sales mix and operating performance with "
            "other regions to identify practices worth testing."
        ),
        (
            "Review customer segment strategies",
            f"{leading_segment['Segment']} generates the largest "
            "revenue share. Develop retention and cross-selling "
            "initiatives while assessing opportunities in other segments."
        ),
        (
            "Evaluate discount policies carefully",
            "The 5% discount group recorded the highest observed "
            "profit margin in this dataset. Test discount strategies "
            "with controlled experiments before changing pricing policy."
        ),
        (
            "Investigate revenue growth",
            "Compare yearly and monthly performance to identify "
            "seasonality, declining periods, and opportunities for "
            "sustainable revenue growth."
        ),
    ]

    recommendation_html = "".join(
        f"""
        <div class="recommendation">
            <h3>{html.escape(title)}</h3>
            <p>{html.escape(description)}</p>
        </div>
        """
        for title, description in recommendations
    )

    insight_html = "".join(
        f"<li>{html.escape(insight)}</li>"
        for insight in insights
    )

    yearly_html = dataframe_to_html(
        yearly,
        currency_columns=["Revenue", "Profit"],
    )

    regional_html = dataframe_to_html(
        regional,
        currency_columns=["Revenue", "Profit"],
    )

    category_html = dataframe_to_html(
        category,
        currency_columns=["Sales"],
        percentage_columns=["Revenue_Share"],
    )

    product_html = dataframe_to_html(
        products,
        currency_columns=["Revenue", "Profit"],
    )

    segment_html = dataframe_to_html(
        segments,
        currency_columns=["Sales"],
        percentage_columns=["Revenue_Share"],
    )

    discount_display = discount.copy()
    discount_display["Discount"] = (
        discount_display["Discount"] * 100
    )

    discount_html = dataframe_to_html(
        discount_display,
        currency_columns=["Revenue", "Profit"],
        percentage_columns=["Profit_Margin"],
    )

    monthly_html = dataframe_to_html(
        monthly,
        currency_columns=["Revenue", "Profit"],
    )

    charts_html = "".join([
        chart_section(
            "yearly_revenue.png",
            "Annual Revenue Performance",
            "Compares total revenue across the three years.",
        ),
        chart_section(
            "monthly_revenue_profit.png",
            "Monthly Revenue and Profit",
            "Shows monthly changes in revenue and profit.",
        ),
        chart_section(
            "regional_revenue.png",
            "Regional Revenue Performance",
            "Highlights differences in revenue across regions.",
        ),
        chart_section(
            "category_revenue_share.png",
            "Revenue by Product Category",
            "Shows each category's contribution to total revenue.",
        ),
        chart_section(
            "customer_segment_revenue.png",
            "Customer Segment Revenue",
            "Compares revenue generated by customer segments.",
        ),
        chart_section(
            "discount_profit_margin.png",
            "Profit Margin by Discount Level",
            "Compares observed profit margins across discount groups.",
        ),
    ])

    interactive_chart_path = CHART_DIR / "interactive_revenue_trend.html"

    if interactive_chart_path.exists():
        interactive_note = (
            "An interactive Plotly version is available separately "
            "in the charts folder as interactive_revenue_trend.html."
        )
    else:
        interactive_note = (
            "The interactive Plotly chart was not found during report generation."
        )

    date_min = df["Order_Date"].min().strftime("%B %d, %Y")
    date_max = df["Order_Date"].max().strftime("%B %d, %Y")

    report_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Day 15 - Executive Business Performance Report</title>

<style>
* {{
    box-sizing: border-box;
}}

body {{
    font-family: Arial, Helvetica, sans-serif;
    background: #f3f5f8;
    color: #263238;
    margin: 0;
    line-height: 1.6;
}}

.container {{
    max-width: 1150px;
    margin: 30px auto;
    padding: 20px;
}}

.hero {{
    background: #183153;
    color: white;
    padding: 42px;
    border-radius: 12px;
    margin-bottom: 25px;
}}

.hero h1 {{
    font-size: 32px;
    margin: 0 0 10px;
}}

.hero p {{
    color: #dce6f1;
    margin: 5px 0;
}}

section {{
    background: white;
    padding: 25px;
    border-radius: 10px;
    margin-bottom: 22px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}}

h2 {{
    color: #183153;
    border-bottom: 2px solid #e6ebf1;
    padding-bottom: 10px;
    margin-top: 0;
}}

h3 {{
    color: #294d73;
}}

.kpi-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 15px;
    margin-bottom: 22px;
}}

.kpi {{
    background: white;
    padding: 22px;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}}

.kpi-label {{
    color: #65758b;
    font-size: 13px;
    text-transform: uppercase;
    font-weight: bold;
}}

.kpi-value {{
    color: #183153;
    font-size: 25px;
    font-weight: bold;
    margin-top: 8px;
}}

.data-table {{
    border-collapse: collapse;
    width: 100%;
    margin: 15px 0;
    font-size: 14px;
}}

.data-table th {{
    background: #183153;
    color: white;
    text-align: left;
    padding: 12px;
}}

.data-table td {{
    padding: 11px;
    border-bottom: 1px solid #e6ebf1;
}}

.data-table tr:nth-child(even) {{
    background: #f6f8fb;
}}

.chart-grid {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(420px, 1fr));
    gap: 18px;
}}

.chart-card {{
    background: #fbfcfe;
    border: 1px solid #e6ebf1;
    padding: 15px;
    border-radius: 9px;
    margin-bottom: 18px;
    min-width: 0;
}}

.chart-card img {{
    width: 100%;
    height: auto;
    display: block;
}}

.recommendation {{
    border-left: 4px solid #3b82a0;
    padding: 5px 18px;
    margin: 18px 0;
    background: #f6f9fc;
}}

.warning {{
    color: #a15c00;
}}

.footer {{
    text-align: center;
    color: #65758b;
    padding: 20px;
    font-size: 13px;
}}

@media (max-width: 600px) {{
    .container {{
        padding: 10px;
    }}

    .hero {{
        padding: 25px;
    }}

    .hero h1 {{
        font-size: 24px;
    }}

    .chart-grid {{
        grid-template-columns: 1fr;
    }}
}}
</style>
</head>

<body>
<div class="container">

<header class="hero">
    <h1>Retail Business Performance</h1>
    <h2 style="color:white;border:0;">Executive Storytelling Report</h2>
    <p><strong>Day 15:</strong> Data Storytelling and Visualization</p>
    <p>Reporting period: {date_min} to {date_max}</p>
    <p>Transactions analyzed: {metrics['total_orders']:,}</p>
</header>

<div class="kpi-grid">
    <div class="kpi">
        <div class="kpi-label">Total Revenue</div>
        <div class="kpi-value">{format_currency(total_revenue)}</div>
    </div>
    <div class="kpi">
        <div class="kpi-label">Total Profit</div>
        <div class="kpi-value">{format_currency(total_profit)}</div>
    </div>
    <div class="kpi">
        <div class="kpi-label">Profit Margin</div>
        <div class="kpi-value">{profit_margin:.2f}%</div>
    </div>
    <div class="kpi">
        <div class="kpi-label">Total Orders</div>
        <div class="kpi-value">{metrics['total_orders']:,}</div>
    </div>
    <div class="kpi">
        <div class="kpi-label">Average Order Value</div>
        <div class="kpi-value">{format_currency(metrics['average_order_value'])}</div>
    </div>
    <div class="kpi">
        <div class="kpi-label">Average Discount</div>
        <div class="kpi-value">{metrics['average_discount']:.2f}%</div>
    </div>
</div>

<section>
    <h2>1. Executive Summary</h2>
    <p>
        The retail dataset contains {len(df):,} transaction records
        covering three calendar years. The business generated
        {format_currency(total_revenue)} in revenue and
        {format_currency(total_profit)} in profit, with an overall
        profit margin of {profit_margin:.2f}%.
    </p>
    <p>
        The leading revenue region was
        <strong>{html.escape(str(leading_region['Region']))}</strong>,
        while
        <strong>{html.escape(str(leading_category['Category']))}</strong>
        was the leading product category.
        The largest customer segment was
        <strong>{html.escape(str(leading_segment['Segment']))}</strong>.
    </p>
    <p>{html.escape(growth_text)}</p>
</section>

<section>
    <h2>2. Key Business Insights</h2>
    <ol>
        {insight_html}
    </ol>
</section>

<section>
    <h2>3. Business Performance Visualizations</h2>
    <div class="chart-grid">
        {charts_html}
    </div>
    <p>{html.escape(interactive_note)}</p>
</section>

<section>
    <h2>4. Yearly Performance</h2>
    <p>
        This table compares revenue, profit, and order volume
        across the reporting years.
    </p>
    {yearly_html}
</section>

<section>
    <h2>5. Regional Performance</h2>
    <p>
        Regional results help identify where revenue is concentrated
        and where further investigation may be useful.
    </p>
    {regional_html}
</section>

<section>
    <h2>6. Product Category Performance</h2>
    {category_html}
</section>

<section>
    <h2>7. Top Five Products</h2>
    {product_html}
</section>

<section>
    <h2>8. Customer Segment Performance</h2>
    {segment_html}
</section>

<section>
    <h2>9. Discount Performance</h2>
    {discount_html}
    <p>
        The highest observed margin does not establish that a particular
        discount caused better profitability. Product mix, transaction
        characteristics, and other factors may influence these results.
        Controlled testing is recommended before changing discount policy.
    </p>
</section>

<section>
    <h2>10. Monthly Performance Data</h2>
    {monthly_html}
</section>

<section>
    <h2>11. Strategic Business Recommendations</h2>
    {recommendation_html}
</section>

<section>
    <h2>12. Methodology and Limitations</h2>
    <ul>
        <li>Analysis uses a simulated retail transaction dataset.</li>
        <li>Revenue is calculated as the sum of transaction sales.</li>
        <li>Profit is calculated as the sum of transaction profit.</li>
        <li>Profit margin is total profit divided by total revenue.</li>
        <li>Average order value is total revenue divided by unique orders.</li>
        <li>Revenue shares are calculated as category or segment revenue divided by total revenue.</li>
        <li>Discount comparisons are observational and do not establish causation.</li>
        <li>Findings should be validated against real business data before operational decisions are made.</li>
    </ul>
</section>

<footer class="footer">
    <p>Day 15 - Data Skills 30-Day Training Project</p>
    <p>Generated using Python, Pandas, Matplotlib, Seaborn, and Plotly.</p>
</footer>

</div>
</body>
</html>
"""

    return report_html


def main():
    print("\nDAY 15 EXECUTIVE STORYTELLING REPORT")
    print("=" * 55)

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    df = load_data()
    metrics = calculate_metrics(df)

    report_html = build_report(df, metrics)

    REPORT_FILE.write_text(report_html, encoding="utf-8")

    print(f"Records analyzed: {len(df):,}")
    print(f"Total revenue: {format_currency(metrics['total_revenue'])}")
    print(f"Total profit: {format_currency(metrics['total_profit'])}")
    print(f"Profit margin: {metrics['profit_margin']:.2f}%")
    print(f"Report saved: {REPORT_FILE}")
    print(f"Report size: {REPORT_FILE.stat().st_size:,} bytes")
    print("\nEXECUTIVE REPORT GENERATION COMPLETE")


if __name__ == "__main__":
    main()
