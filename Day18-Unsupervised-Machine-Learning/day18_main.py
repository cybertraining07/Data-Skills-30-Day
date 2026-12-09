
"""Day 18: Complete reproducible unsupervised learning pipeline."""

import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"
TEST_DIR = BASE_DIR / "tests"

PIPELINE_STEPS = [
    ("K-Means clustering", "day18_clustering.py"),
    ("Advanced clustering diagnostics", "day18_advanced_clustering.py"),
    ("DBSCAN parameter experiments", "day18_dbscan.py"),
    ("Visualizations and business profiling", "day18_visualizations.py"),
    ("Excel report generation", "day18_excel_report.py"),
]


def run_step(description, script_name):
    """Execute one project module and stop if it fails."""

    script_path = BASE_DIR / script_name

    if not script_path.exists():
        raise FileNotFoundError(f"Pipeline module not found: {script_path}")

    print("\n" + "=" * 70, flush=True)
    print(f"RUNNING: {description}", flush=True)
    print("=" * 70, flush=True)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=True,
    )

    print(f"\nSUCCESS: {description}", flush=True)


def validate_outputs():
    """Verify that all expected deliverables were generated."""

    expected_outputs = [
        "clustering_summary.json",
        "advanced_clustering_summary.json",
        "dbscan_summary.json",
        "kmeans_model_comparison.csv",
        "hierarchical_model_comparison.csv",
        "dbscan_model_comparison.csv",
        "transaction_cluster_assignments.csv",
        "dbscan_transaction_assignments.csv",
        "kmeans_cluster_business_profiles.csv",
        "kmeans_cluster_categorical_profiles.csv",
        "pca_transaction_projection.csv",
        "best_kmeans_model.joblib",
        "best_dbscan_model.joblib",
        "feature_scaler.joblib",
        "Day18_Unsupervised_Machine_Learning_Report.xlsx",
    ]

    expected_charts = [
        "kmeans_cluster_sizes.png",
        "kmeans_pca_clusters.png",
        "dbscan_cluster_distribution.png",
        "dbscan_pca_clusters.png",
    ]

    missing = []

    for filename in expected_outputs:
        if not (OUTPUT_DIR / filename).is_file():
            missing.append(str(OUTPUT_DIR / filename))

    for filename in expected_charts:
        if not (CHART_DIR / filename).is_file():
            missing.append(str(CHART_DIR / filename))

    if missing:
        print("\nMissing deliverables:", flush=True)

        for item in missing:
            print(f"- {item}", flush=True)

        raise FileNotFoundError("Pipeline output validation failed.")

    print("\nAll expected deliverables are present.", flush=True)
    print(f"Output files checked: {len(expected_outputs)}", flush=True)
    print(f"Chart files checked: {len(expected_charts)}", flush=True)


def run_tests():
    """Run the Day 18 automated test suite."""

    print("\n" + "=" * 70, flush=True)
    print("RUNNING AUTOMATED TESTS", flush=True)
    print("=" * 70, flush=True)

    subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            str(TEST_DIR),
            "-v",
        ],
        cwd=BASE_DIR.parent,
        check=True,
    )


def main():
    print("=" * 70, flush=True)
    print("DAY 18 — COMPLETE UNSUPERVISED MACHINE LEARNING PIPELINE", flush=True)
    print("=" * 70, flush=True)

    try:
        for description, script_name in PIPELINE_STEPS:
            run_step(description, script_name)

        print("\n" + "=" * 70, flush=True)
        print("VALIDATING PROJECT DELIVERABLES", flush=True)
        print("=" * 70, flush=True)

        validate_outputs()
        run_tests()

    except subprocess.CalledProcessError as error:
        print(
            f"\nPIPELINE FAILED: A step exited with code {error.returncode}",
            flush=True,
        )
        raise SystemExit(error.returncode)

    except (FileNotFoundError, OSError) as error:
        print(f"\nPIPELINE FAILED: {error}", flush=True)
        raise SystemExit(1)

    print("\n" + "=" * 70, flush=True)
    print("DAY 18 PIPELINE COMPLETED SUCCESSFULLY", flush=True)
    print("=" * 70, flush=True)
    print("All five processing modules completed.", flush=True)
    print("All expected deliverables were verified.", flush=True)
    print("Automated tests completed successfully.", flush=True)


if __name__ == "__main__":
    main()
