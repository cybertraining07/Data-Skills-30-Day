
"""Run the complete Day 17 predictive analytics pipeline."""

from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent


def run_step(description, command):
    """Run one pipeline step and stop if it fails."""
    print("\n" + "=" * 65, flush=True)
    print(description, flush=True)
    print("=" * 65, flush=True)

    try:
        subprocess.run(
            command,
            cwd=BASE_DIR,
            check=True
        )
    except subprocess.CalledProcessError as error:
        print(
            f"\nERROR: Step failed with exit code {error.returncode}.",
            flush=True
        )
        sys.exit(error.returncode)

    print(f"\nSUCCESS: {description}", flush=True)


def main():
    print("\nDAY 17 — PREDICTIVE ANALYTICS PIPELINE", flush=True)
    print(f"Project directory: {BASE_DIR}", flush=True)

    # Step 1: Train and evaluate machine learning models.
    run_step(
        "STEP 1 — MODEL TRAINING AND EVALUATION",
        [sys.executable, str(BASE_DIR / "day17_model.py")]
    )

    # Step 2: Generate model performance visualizations.
    run_step(
        "STEP 2 — VISUALIZATION GENERATION",
        [sys.executable, str(BASE_DIR / "day17_visualizations.py")]
    )

    # Step 3: Generate the Excel business report.
    run_step(
        "STEP 3 — EXCEL REPORT GENERATION",
        [sys.executable, str(BASE_DIR / "day17_excel_report.py")]
    )

    # Step 4: Run the automated test suite.
    run_step(
        "STEP 4 — AUTOMATED TESTING",
        [
            sys.executable,
            "-m",
            "pytest",
            str(BASE_DIR / "tests" / "test_day17.py"),
            "-v",
            "-o",
            "addopts="
        ]
    )

    print("\n" + "=" * 65, flush=True)
    print("DAY 17 PIPELINE COMPLETED SUCCESSFULLY", flush=True)
    print("Model training: completed", flush=True)
    print("Visualizations: generated", flush=True)
    print("Excel report: generated", flush=True)
    print("Automated tests: passed", flush=True)
    print("=" * 65, flush=True)


if __name__ == "__main__":
    main()
