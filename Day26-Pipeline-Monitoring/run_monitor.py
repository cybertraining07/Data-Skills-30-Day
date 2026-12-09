
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
REPOSITORY_DIR = PROJECT_DIR.parent

sys.path.insert(0, str(PROJECT_DIR / "monitoring"))
sys.path.insert(0, str(REPOSITORY_DIR / "Day25-Automated-ETL-Pipeline"))

from pipeline_monitor import monitor_pipeline
from etl_pipeline import run_pipeline


if __name__ == "__main__":
    print("=" * 55)
    print("DAY 26 — PIPELINE MONITORING SYSTEM")
    print("=" * 55)

    result = monitor_pipeline(
        pipeline_function=run_pipeline,
        pipeline_name="Day 25 Retail ETL Pipeline",
    )

    print(f"\nPipeline status: {result['status']}")
    print(f"Execution duration: {result['duration_seconds']} seconds")

    if result["status"] == "SUCCESS":
        print(f"Extracted: {result['result']['extracted']}")
        print(f"Processed: {result['result']['processed']}")
        print(f"Rejected: {result['result']['rejected']}")
        print(f"Total revenue: {result['result']['total_revenue']:.2f}")
    else:
        print(f"Pipeline error: {result['error']}")

    print("\nMonitoring report generated.")
