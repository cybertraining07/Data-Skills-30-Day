
from pathlib import Path
import subprocess
import sys


BASE_DIR = Path(__file__).resolve().parent

REQUIRED_FILES = [
    BASE_DIR / "Dockerfile",
    BASE_DIR / ".dockerignore",
    BASE_DIR / "requirements.txt",
    BASE_DIR / "api" / "main.py",
    BASE_DIR / "models" / "best_ensemble_model.joblib",
    BASE_DIR / "tests" / "test_api.py",
    BASE_DIR / "README.md",
]


def verify_project_files():
    print("=" * 65)
    print("DAY 22 — DOCKER DEPLOYMENT PIPELINE")
    print("=" * 65)

    missing_files = []

    for file_path in REQUIRED_FILES:
        if file_path.exists():
            print(f"[PASS] {file_path.relative_to(BASE_DIR)}")
        else:
            print(f"[FAIL] {file_path.relative_to(BASE_DIR)}")
            missing_files.append(file_path)

    if missing_files:
        raise FileNotFoundError(
            f"{len(missing_files)} required project files are missing."
        )

    print("\nAll required project files verified.")


def run_tests():
    print("\nRunning Day22 API test suite...")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(BASE_DIR / "tests"),
            "-v",
        ],
        cwd=BASE_DIR,
        check=False,
    )

    if result.returncode != 0:
        raise RuntimeError("Day22 API tests failed.")

    print("\nAll Day22 API tests passed.")


def main():
    verify_project_files()
    run_tests()

    print("\n" + "=" * 65)
    print("DAY 22 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    main()
