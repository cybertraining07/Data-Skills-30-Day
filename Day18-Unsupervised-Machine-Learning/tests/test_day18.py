
"""Automated tests for Day 18 unsupervised machine learning."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR))

from day18_clustering import (
    DATA_PATH,
    OUTPUT_DIR,
    load_and_prepare_data,
)


@pytest.fixture(scope="module")
def prepared_data():
    return load_and_prepare_data()


def test_dataset_exists():
    assert DATA_PATH.exists()


def test_dataset_has_5000_transactions(prepared_data):
    df, _, _, _ = prepared_data
    assert len(df) == 5000


def test_dataset_has_17_original_columns(prepared_data):
    df, _, _, _ = prepared_data
    assert df.shape[1] == 17


def test_dataset_has_no_missing_values(prepared_data):
    df, features, scaled, _ = prepared_data

    assert df.isnull().sum().sum() == 0
    assert features.isnull().sum().sum() == 0
    assert scaled.isnull().sum().sum() == 0


def test_feature_engineering_creates_18_features(prepared_data):
    _, features, _, _ = prepared_data
    assert features.shape[1] == 18


def test_scaled_features_are_finite(prepared_data):
    _, _, scaled, _ = prepared_data
    assert np.isfinite(scaled.to_numpy()).all()


def test_scaled_features_have_approximately_zero_mean(prepared_data):
    _, _, scaled, _ = prepared_data

    means = scaled.mean().abs()
    assert (means < 1e-9).all()


def test_scaled_features_have_unit_standard_deviation(prepared_data):
    _, _, scaled, _ = prepared_data

    standard_deviations = scaled.std(ddof=0)
    assert np.allclose(standard_deviations, 1.0, atol=1e-9)


def test_kmeans_produces_four_clusters(prepared_data):
    _, _, scaled, _ = prepared_data

    model = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=20,
        max_iter=500,
    )

    labels = model.fit_predict(scaled)

    assert len(np.unique(labels)) == 4
    assert len(labels) == 5000


def test_kmeans_silhouette_is_valid(prepared_data):
    _, _, scaled, _ = prepared_data

    model = KMeans(
        n_clusters=4,
        random_state=42,
        n_init=20,
    )

    labels = model.fit_predict(scaled)
    score = silhouette_score(scaled, labels)

    assert -1 <= score <= 1
    assert score > 0


def test_hierarchical_clustering_produces_eight_clusters(prepared_data):
    _, _, scaled, _ = prepared_data

    model = AgglomerativeClustering(
        n_clusters=8,
        linkage="ward",
    )

    labels = model.fit_predict(scaled)

    assert len(np.unique(labels)) == 8
    assert len(labels) == 5000


def test_kmeans_cluster_assignments_cover_all_transactions():
    path = OUTPUT_DIR / "transaction_cluster_assignments.csv"

    assert path.exists()

    assignments = pd.read_csv(path)

    assert len(assignments) == 5000
    assert assignments["cluster"].nunique() == 4
    assert assignments["cluster"].notnull().all()


def test_dbscan_experiments_have_twelve_results():
    path = OUTPUT_DIR / "dbscan_model_comparison.csv"

    assert path.exists()

    results = pd.read_csv(path)

    assert len(results) == 12
    assert results["clusters"].min() >= 1
    assert results["noise_percentage"].between(0, 100).all()


def test_dbscan_assignments_cover_all_transactions():
    path = OUTPUT_DIR / "dbscan_transaction_assignments.csv"

    assert path.exists()

    assignments = pd.read_csv(path)

    assert len(assignments) == 5000
    assert "dbscan_cluster" in assignments.columns
    assert assignments["dbscan_cluster"].notnull().all()
    assert -1 in assignments["dbscan_cluster"].unique()


def test_business_profiles_cover_four_clusters():
    path = OUTPUT_DIR / "kmeans_cluster_business_profiles.csv"

    assert path.exists()

    profiles = pd.read_csv(path)

    assert len(profiles) == 4
    assert profiles["cluster"].nunique() == 4
    assert profiles["transaction_count"].sum() == 5000


def test_pca_projection_has_5000_rows_and_two_components():
    path = OUTPUT_DIR / "pca_transaction_projection.csv"

    assert path.exists()

    projection = pd.read_csv(path)

    assert projection.shape == (5000, 2)
    assert list(projection.columns) == ["PC1", "PC2"]


def test_expected_charts_exist():
    chart_names = [
        "dbscan_cluster_distribution.png",
        "dbscan_pca_clusters.png",
        "kmeans_cluster_sizes.png",
        "kmeans_pca_clusters.png",
    ]

    for chart_name in chart_names:
        chart_path = PROJECT_DIR / "charts" / chart_name
        assert chart_path.exists()
        assert chart_path.stat().st_size > 0


def test_model_artifacts_exist():
    expected_files = [
        "best_kmeans_model.joblib",
        "feature_scaler.joblib",
        "best_dbscan_model.joblib",
        "clustering_summary.json",
        "advanced_clustering_summary.json",
        "dbscan_summary.json",
    ]

    for filename in expected_files:
        path = OUTPUT_DIR / filename
        assert path.exists()
        assert path.stat().st_size > 0
