
"""
DAY 21 — MODEL DEPLOYMENT
Automated validation pipeline.
"""

from pathlib import Path
import subprocess
import sys

BASE_DIR = Path(__file__).resolve().parent

def main():
    print("=" * 65)
    print("DAY 21 — MODEL DEPLOYMENT PIPELINE")
    print("=" * 65)

    model_path = BASE_DIR / "models" / "best_ensemble_model.joblib"

    print("\nSTEP 1 — VERIFY DEPLOYED MODEL")
    if not model_path.exists():
        raise FileNotFoundError(
            f"Model artifact not found: {model_path}"
        )

    print(f"Model found: {model_path.name}")

    print("\nSTEP 2 — RUN API AUTOMATED TESTS")
    subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/test_api.py",
            "-v",
        ],
        cwd=BASE_DIR,
        check=True,
    )

    print("\n" + "=" * 65)
    print("DAY 21 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
