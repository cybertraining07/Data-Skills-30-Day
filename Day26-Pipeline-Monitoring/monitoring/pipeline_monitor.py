
import sqlite3
import time
from datetime import datetime, timezone
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parents[1]
DATABASE_DIR = PROJECT_DIR / "data"
DATABASE_FILE = DATABASE_DIR / "pipeline_monitor.db"
REPORT_DIR = PROJECT_DIR / "reports"
REPORT_FILE = REPORT_DIR / "pipeline_monitor_report.txt"


def initialize_database():
    """Create the monitoring database and execution history table."""
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS pipeline_runs (
                run_id INTEGER PRIMARY KEY AUTOINCREMENT,
                pipeline_name TEXT NOT NULL,
                status TEXT NOT NULL,
                start_time TEXT NOT NULL,
                end_time TEXT NOT NULL,
                duration_seconds REAL NOT NULL,
                extracted_records INTEGER NOT NULL,
                processed_records INTEGER NOT NULL,
                rejected_records INTEGER NOT NULL,
                total_revenue REAL NOT NULL,
                error_message TEXT
            )
        """)


def record_pipeline_run(
    pipeline_name,
    status,
    start_time,
    end_time,
    duration_seconds,
    extracted_records=0,
    processed_records=0,
    rejected_records=0,
    total_revenue=0.0,
    error_message=None,
):
    """Store a pipeline execution record in SQLite."""
    initialize_database()

    with sqlite3.connect(DATABASE_FILE) as connection:
        connection.execute("""
            INSERT INTO pipeline_runs (
                pipeline_name,
                status,
                start_time,
                end_time,
                duration_seconds,
                extracted_records,
                processed_records,
                rejected_records,
                total_revenue,
                error_message
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            pipeline_name,
            status,
            start_time,
            end_time,
            round(duration_seconds, 4),
            extracted_records,
            processed_records,
            rejected_records,
            round(total_revenue, 2),
            error_message,
        ))


def get_pipeline_history():
    """Retrieve all recorded pipeline executions."""
    initialize_database()

    with sqlite3.connect(DATABASE_FILE) as connection:
        return connection.execute("""
            SELECT *
            FROM pipeline_runs
            ORDER BY run_id DESC
        """).fetchall()


def get_pipeline_statistics():
    """Calculate success, failure, and execution statistics."""
    initialize_database()

    with sqlite3.connect(DATABASE_FILE) as connection:
        result = connection.execute("""
            SELECT
                COUNT(*) AS total_runs,
                SUM(CASE WHEN status = 'SUCCESS' THEN 1 ELSE 0 END),
                SUM(CASE WHEN status = 'FAILED' THEN 1 ELSE 0 END),
                AVG(duration_seconds),
                SUM(processed_records)
            FROM pipeline_runs
        """).fetchone()

    return {
        "total_runs": result[0] or 0,
        "successful_runs": result[1] or 0,
        "failed_runs": result[2] or 0,
        "average_duration": round(result[3] or 0.0, 4),
        "total_processed_records": result[4] or 0,
    }


def generate_monitoring_report():
    """Generate a text report containing pipeline monitoring statistics."""
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    stats = get_pipeline_statistics()
    history = get_pipeline_history()

    lines = [
        "DAY 26 — PIPELINE MONITORING REPORT",
        "=" * 55,
        "",
        "EXECUTION STATISTICS",
        "-" * 55,
        f"Total runs: {stats['total_runs']}",
        f"Successful runs: {stats['successful_runs']}",
        f"Failed runs: {stats['failed_runs']}",
        f"Average duration: {stats['average_duration']} seconds",
        f"Total processed records: {stats['total_processed_records']}",
        "",
        "RECENT PIPELINE EXECUTIONS",
        "-" * 55,
    ]

    if not history:
        lines.append("No pipeline executions recorded yet.")
    else:
        for run in history:
            lines.append(
                f"Run {run[0]} | {run[1]} | {run[2]} | "
                f"Processed: {run[7]} | Duration: {run[5]} seconds"
            )

    REPORT_FILE.write_text("\n".join(lines), encoding="utf-8")

    return REPORT_FILE


def monitor_pipeline(pipeline_function, pipeline_name="Day 25 ETL Pipeline"):
    """Execute and monitor a pipeline, recording success or failure."""
    start_time = datetime.now(timezone.utc)
    start_clock = time.perf_counter()

    status = "SUCCESS"
    result = {}
    error_message = None

    try:
        result = pipeline_function()
    except Exception as error:
        status = "FAILED"
        error_message = f"{type(error).__name__}: {error}"

    end_clock = time.perf_counter()
    end_time = datetime.now(timezone.utc)
    duration = end_clock - start_clock

    record_pipeline_run(
        pipeline_name=pipeline_name,
        status=status,
        start_time=start_time.isoformat(),
        end_time=end_time.isoformat(),
        duration_seconds=duration,
        extracted_records=result.get("extracted", 0),
        processed_records=result.get("processed", 0),
        rejected_records=result.get("rejected", 0),
        total_revenue=result.get("total_revenue", 0.0),
        error_message=error_message,
    )

    generate_monitoring_report()

    return {
        "status": status,
        "duration_seconds": round(duration, 4),
        "result": result,
        "error": error_message,
    }
