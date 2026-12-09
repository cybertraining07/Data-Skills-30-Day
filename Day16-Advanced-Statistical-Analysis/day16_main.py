
from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent

WORKFLOW = [
    "day16_generate_data.py",
    "day16_analysis.py",
    "day16_visualizations.py",
    "day16_excel_report.py",
]


def run_step(script):
    script_path = BASE_DIR / script

    print("\n" + "=" * 65)
    print(f"RUNNING: {script}")
    print("=" * 65)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=True,
    )


def main():
    print("=" * 65)
    print("DAY 16 — COMPLETE PROJECT PIPELINE")
    print("=" * 65)

    for script in WORKFLOW:
        run_step(script)

    print("\n" + "=" * 65)
    print("RUNNING AUTOMATED TESTS")
    print("=" * 65)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "-v",
            "-o",
            "addopts=",
        ],
        cwd=BASE_DIR,
        check=True,
    )

    print("\n" + "=" * 65)
    print("DAY 16 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)
    print("Dataset: data/business_performance_day16.csv")
    print("Charts: charts/")
    print("Analysis outputs: outputs/")
    print("Excel report: outputs/Day16_Advanced_Statistical_Analysis.xlsx")
    print("Automated tests: PASSED")
    print("=" * 65)


if __name__ == "__main__":
    main()
