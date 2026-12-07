
from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent

SCRIPTS = [
    ("Generating customer and transaction data", "day11_generate_data.py"),
    ("Running customer cohort analysis", "day11_cohort.py"),
    ("Creating cohort visualizations", "day11_visualizations.py"),
    ("Generating Excel business report", "day11_excel_report.py"),
]


def run_script(description, script_name):
    script_path = BASE_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(f"Required script not found: {script_path}")

    print("\n" + "=" * 65)
    print(description)
    print("=" * 65)

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError(
            f"{script_name} failed with exit code {result.returncode}"
        )


def main():
    print("=" * 65)
    print("DAY 11: CUSTOMER COHORT ANALYSIS")
    print("=" * 65)

    try:
        for description, script_name in SCRIPTS:
            run_script(description, script_name)

        print("\n" + "=" * 65)
        print("DAY 11 PROJECT COMPLETED SUCCESSFULLY")
        print("=" * 65)
        print(f"Project directory: {BASE_DIR}")
        print(f"Output directory: {BASE_DIR / 'outputs'}")

    except (FileNotFoundError, RuntimeError) as error:
        print(f"\nPROJECT ERROR: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
