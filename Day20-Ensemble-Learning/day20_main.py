
"""
DAY 20 — ENSEMBLE LEARNING
Complete automated pipeline runner.
"""

from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

STEPS = [
    (
        "ENSEMBLE MODEL TRAINING",
        [sys.executable, "day20_ensemble_learning.py"],
    ),
    (
        "VISUALIZATION GENERATION",
        [sys.executable, "day20_visualizations.py"],
    ),
    (
        "EXCEL REPORT GENERATION",
        [sys.executable, "day20_excel_report.py"],
    ),
    (
        "AUTOMATED TEST SUITE",
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/test_day20.py",
            "-v",
        ],
    ),
]


def main():
    print("=" * 65)
    print("DAY 20 — ENSEMBLE LEARNING PIPELINE")
    print("=" * 65)

    for step_number, (name, command) in enumerate(STEPS, start=1):
        print(f"\nSTEP {step_number}/{len(STEPS)}: {name}")
        print("-" * 65)

        subprocess.run(
            command,
            cwd=BASE_DIR,
            check=True,
        )

        print(f"\nCOMPLETED: {name}")

    print("\n" + "=" * 65)
    print("DAY 20 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
