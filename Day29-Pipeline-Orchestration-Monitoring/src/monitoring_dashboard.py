from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

HISTORY_PATH = BASE_DIR / "reports" / "pipeline_run_history.csv"
SUMMARY_PATH = BASE_DIR / "reports" / "latest_run_summary.json"
DASHBOARD_PATH = BASE_DIR / "reports" / "pipeline_monitoring_dashboard.html"


def generate_dashboard():
    if not HISTORY_PATH.exists():
        raise FileNotFoundError("Pipeline execution history not found.")

    history = pd.read_csv(HISTORY_PATH)

    if history.empty:
        raise ValueError("No pipeline execution records available.")

    total_runs = len(history)
    successful_runs = int((history["status"] == "SUCCESS").sum())
    failed_runs = int((history["status"] == "FAILED").sum())

    success_rate = successful_runs / total_runs * 100
    average_duration = history["duration_seconds"].mean()

    latest = history.iloc[-1]

    total_revenue = history["total_revenue"].sum()
    total_profit = history["total_profit"].sum()

    table_html = history.to_html(
        index=False,
        classes="history-table",
        border=0,
        float_format=lambda value: f"{value:,.2f}",
    )

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Day 29 Pipeline Monitoring Dashboard</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f3f4f6;
    color: #1f2937;
    margin: 0;
    padding: 30px;
}}
.container {{
    max-width: 1100px;
    margin: auto;
}}
h1 {{ color: #111827; }}
.subtitle {{ color: #6b7280; }}
.metrics {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
    gap: 16px;
    margin: 25px 0;
}}
.card {{
    background: white;
    padding: 22px;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}}
.card h3 {{
    font-size: 14px;
    color: #6b7280;
    margin-top: 0;
}}
.value {{
    font-size: 26px;
    font-weight: bold;
}}
.success {{ color: #15803d; }}
.failure {{ color: #dc2626; }}
section {{
    background: white;
    padding: 22px;
    border-radius: 10px;
    margin-top: 20px;
    overflow-x: auto;
}}
.history-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}}
.history-table th, .history-table td {{
    padding: 12px;
    border-bottom: 1px solid #e5e7eb;
    text-align: left;
}}
.history-table th {{
    background: #f9fafb;
}}
footer {{
    margin-top: 25px;
    color: #6b7280;
    font-size: 12px;
}}
</style>
</head>
<body>
<div class="container">

<h1>Pipeline Monitoring Dashboard</h1>
<p class="subtitle">Day 29 — Data Pipeline Orchestration and Monitoring</p>

<div class="metrics">

<div class="card">
<h3>Total Pipeline Runs</h3>
<div class="value">{total_runs}</div>
</div>

<div class="card">
<h3>Successful Runs</h3>
<div class="value success">{successful_runs}</div>
</div>

<div class="card">
<h3>Failed Runs</h3>
<div class="value failure">{failed_runs}</div>
</div>

<div class="card">
<h3>Success Rate</h3>
<div class="value">{success_rate:.1f}%</div>
</div>

<div class="card">
<h3>Average Execution Time</h3>
<div class="value">{average_duration:.4f}s</div>
</div>

<div class="card">
<h3>Latest Pipeline Status</h3>
<div class="value">{latest['status']}</div>
</div>

</div>

<section>
<h2>Business Performance</h2>
<p>Total recorded revenue across runs: <strong>${total_revenue:,.2f}</strong></p>
<p>Total recorded profit across runs: <strong>${total_profit:,.2f}</strong></p>
<p>Latest run revenue: <strong>${latest['total_revenue']:,.2f}</strong></p>
<p>Latest run profit: <strong>${latest['total_profit']:,.2f}</strong></p>
</section>

<section>
<h2>Pipeline Execution History</h2>
{table_html}
</section>

<footer>
Generated from the pipeline execution history CSV.
This dashboard reflects recorded executions, not live pipeline activity.
</footer>

</div>
</body>
</html>
"""

    DASHBOARD_PATH.parent.mkdir(parents=True, exist_ok=True)
    DASHBOARD_PATH.write_text(html, encoding="utf-8")

    print("\nPIPELINE MONITORING DASHBOARD GENERATED")
    print("-" * 45)
    print(f"Total runs: {total_runs}")
    print(f"Successful runs: {successful_runs}")
    print(f"Failed runs: {failed_runs}")
    print(f"Success rate: {success_rate:.1f}%")
    print(f"Average execution time: {average_duration:.4f} seconds")
    print(f"Dashboard: {DASHBOARD_PATH}")


if __name__ == "__main__":
    generate_dashboard()