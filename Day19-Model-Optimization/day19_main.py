
"""
DAY 19 — COMPLETE PROJECT PIPELINE
Model Optimization and Hyperparameter Tuning

Execution order:
1. Baseline model training
2. Hyperparameter optimization
3. Model visualizations
4. Excel report generation
5. Automated test suite
"""

from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent


def run_step(description, command):
    """Execute one pipeline step and stop if it fails."""

    print("\n" + "=" * 65, flush=True)
    print(description, flush=True)
    print("=" * 65, flush=True)

    subprocess.run(
        command,
        cwd=BASE_DIR,
        check=True,
    )

    print(f"\nCompleted: {description}", flush=True)


def main():
    print("=" * 65)
    print("DAY 19 — MODEL OPTIMIZATION PIPELINE")
    print("=" * 65)

    steps = [
        (
            "STEP 1 — BASELINE MODEL TRAINING",
            [
                sys.executable,
                "day19_model_optimization.py",
            ],
        ),
        (
            "STEP 2 — HYPERPARAMETER OPTIMIZATION",
            [
                sys.executable,
                "day19_hyperparameter_tuning.py",
            ],
        ),
        (
            "STEP 3 — GENERATE MODEL VISUALIZATIONS",
            [
                sys.executable,
                "day19_visualizations.py",
            ],
        ),
        (
            "STEP 4 — GENERATE EXCEL REPORT",
            [
                sys.executable,
                "day19_excel_report.py",
            ],
        ),
        (
            "STEP 5 — RUN AUTOMATED TESTS",
            [
                sys.executable,
                "-m",
                "pytest",
                "-v",
                "tests/test_day19.py",
            ],
        ),
    ]

    try:
        for description, command in steps:
            run_step(description, command)

    except subprocess.CalledProcessError as error:
        print("\nPIPELINE FAILED", flush=True)
        print(f"Failed command: {error.cmd}", flush=True)
        print(f"Exit code: {error.returncode}", flush=True)
        sys.exit(error.returncode)

    print("\n" + "=" * 65)
    print("DAY 19 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
