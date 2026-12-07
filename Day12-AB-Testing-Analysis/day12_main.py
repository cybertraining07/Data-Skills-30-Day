
from pathlib import Path
import subprocess
import sys


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

PIPELINE_STEPS = [
    {
        "name": "Dataset Generation",
        "script": "day12_generate_data.py",
    },
    {
        "name": "Statistical Analysis",
        "script": "day12_analysis.py",
    },
    {
        "name": "Visualization Generation",
        "script": "day12_visualizations.py",
    },
    {
        "name": "Excel Report Generation",
        "script": "day12_excel_report.py",
    },
]


# --------------------------------------------------
# RUN PIPELINE
# --------------------------------------------------

def run_pipeline():
    """Execute all Day 12 project stages in sequence."""

    print("\n" + "=" * 65)
    print("DAY 12: A/B TESTING AND STATISTICAL ANALYSIS")
    print("COMPLETE PROJECT PIPELINE")
    print("=" * 65)

    for number, step in enumerate(PIPELINE_STEPS, start=1):

        script_path = BASE_DIR / step["script"]

        print("\n" + "-" * 65)
        print(f"STEP {number}/{len(PIPELINE_STEPS)}: {step['name']}")
        print("-" * 65)

        if not script_path.exists():
            raise FileNotFoundError(
                f"Required script not found: {script_path}"
            )

        subprocess.run(
            [sys.executable, str(script_path)],
            cwd=BASE_DIR,
            check=True,
        )

        print(f"\nSUCCESS: {step['name']} completed.")

    print("\n" + "=" * 65)
    print("DAY 12 PIPELINE COMPLETED SUCCESSFULLY!")
    print("=" * 65)

    print("\nGenerated project outputs:")

    output_dir = BASE_DIR / "outputs"

    for output_file in sorted(output_dir.iterdir()):
        if output_file.is_file():
            print(
                f"- {output_file.name} "
                f"({output_file.stat().st_size:,} bytes)"
            )

    print("\nAll Day 12 stages completed.")


# --------------------------------------------------
# SCRIPT ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    try:
        run_pipeline()

    except subprocess.CalledProcessError as error:
        print(
            f"\nPIPELINE FAILED: "
            f"{error.cmd[1]} returned exit code {error.returncode}"
        )
        sys.exit(error.returncode)

    except Exception as error:
        print(f"\nPIPELINE ERROR: {error}")
        sys.exit(1)
