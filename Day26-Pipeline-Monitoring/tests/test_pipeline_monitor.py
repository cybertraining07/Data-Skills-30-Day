
import sys
import sqlite3
from pathlib import Path

import pytest

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "monitoring"))

import pipeline_monitor as monitor


@pytest.fixture
def isolated_monitoring_database(tmp_path, monkeypatch):
    database_dir = tmp_path / "data"
    report_dir = tmp_path / "reports"

    monkeypatch.setattr(monitor, "DATABASE_DIR", database_dir)
    monkeypatch.setattr(monitor, "DATABASE_FILE", database_dir / "test.db")
    monkeypatch.setattr(monitor, "REPORT_DIR", report_dir)
    monkeypatch.setattr(monitor, "REPORT_FILE", report_dir / "report.txt")

    monitor.initialize_database()
    return database_dir / "test.db"


def test_initialize_database_creates_table(isolated_monitoring_database):
    with sqlite3.connect(isolated_monitoring_database) as connection:
        result = connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' "
            "AND name='pipeline_runs'"
        ).fetchone()

    assert result is not None


def test_record_pipeline_run(isolated_monitoring_database):
    monitor.record_pipeline_run(
        "Test Pipeline",
        "SUCCESS",
        "2026-12-08T10:00:00+00:00",
        "2026-12-08T10:00:01+00:00",
        1.0,
        20,
        20,
        0,
        9585.0,
    )

    history = monitor.get_pipeline_history()

    assert len(history) == 1
    assert history[0][1] == "Test Pipeline"
    assert history[0][2] == "SUCCESS"
    assert history[0][7] == 20


def test_successful_pipeline_monitoring(isolated_monitoring_database):
    def successful_pipeline():
        return {
            "extracted": 20,
            "processed": 20,
            "rejected": 0,
            "total_revenue": 9585.0,
        }

    result = monitor.monitor_pipeline(
        successful_pipeline, "Successful Test"
    )

    assert result["status"] == "SUCCESS"
    assert result["result"]["processed"] == 20

    history = monitor.get_pipeline_history()
    assert len(history) == 1
    assert history[0][2] == "SUCCESS"


def test_failed_pipeline_monitoring(isolated_monitoring_database):
    def failing_pipeline():
        raise ValueError("Simulated pipeline failure")

    result = monitor.monitor_pipeline(
        failing_pipeline, "Failed Test"
    )

    assert result["status"] == "FAILED"
    assert "Simulated pipeline failure" in result["error"]

    history = monitor.get_pipeline_history()
    assert len(history) == 1
    assert history[0][2] == "FAILED"
    assert "ValueError" in history[0][10]


def test_pipeline_statistics(isolated_monitoring_database):
    monitor.record_pipeline_run(
        "Success Test",
        "SUCCESS",
        "start",
        "end",
        1.0,
        20,
        20,
        0,
        9585.0,
    )

    monitor.record_pipeline_run(
        "Failure Test",
        "FAILED",
        "start",
        "end",
        2.0,
        error_message="Test failure",
    )

    stats = monitor.get_pipeline_statistics()

    assert stats["total_runs"] == 2
    assert stats["successful_runs"] == 1
    assert stats["failed_runs"] == 1
    assert stats["total_processed_records"] == 20
    assert stats["average_duration"] == 1.5


def test_monitoring_report_generation(
    isolated_monitoring_database,
):
    monitor.record_pipeline_run(
        "Report Test",
        "SUCCESS",
        "start",
        "end",
        1.0,
        20,
        20,
        0,
        9585.0,
    )

    report_path = monitor.generate_monitoring_report()
    report = report_path.read_text(encoding="utf-8")

    assert report_path.exists()
    assert "Total runs: 1" in report
    assert "Successful runs: 1" in report
    assert "Failed runs: 0" in report
    assert "Total processed records: 20" in report
