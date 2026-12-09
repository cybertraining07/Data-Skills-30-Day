from pathlib import Path

import joblib
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "customer_churn.csv"
MODEL_PATH = BASE_DIR / "models" / "best_customer_churn_model.joblib"
REPORTS_DIR = BASE_DIR / "reports"


def load_data():
    return pd.read_csv(DATA_PATH)


def test_dataset_has_5000_rows():
    data = load_data()
    assert len(data) == 5000


def test_dataset_has_12_columns():
    data = load_data()
    assert len(data.columns) == 12


def test_dataset_has_no_missing_values():
    data = load_data()
    assert data.isnull().sum().sum() == 0


def test_dataset_has_no_duplicate_customers():
    data = load_data()
    assert data["customer_id"].is_unique


def test_dataset_contains_required_columns():
    data = load_data()

    required = {
        "customer_id",
        "age",
        "tenure_months",
        "contract",
        "internet_service",
        "payment_method",
        "support_tickets",
        "monthly_charges",
        "total_charges",
        "paperless_billing",
        "dependents",
        "churn",
    }

    assert required.issubset(data.columns)


def test_churn_target_is_binary():
    data = load_data()
    assert set(data["churn"].unique()).issubset({0, 1})


def test_churn_and_retained_counts_equal_total():
    data = load_data()

    churned = int(data["churn"].sum())
    retained = len(data) - churned

    assert churned + retained == 5000


def test_churn_rate_is_valid():
    data = load_data()

    churn_rate = data["churn"].mean()

    assert 0 < churn_rate < 1


def test_customer_ages_are_valid():
    data = load_data()

    assert data["age"].between(18, 100).all()


def test_tenure_is_valid():
    data = load_data()

    assert data["tenure_months"].between(1, 72).all()


def test_monthly_charges_are_positive():
    data = load_data()

    assert (data["monthly_charges"] > 0).all()


def test_total_charges_are_positive():
    data = load_data()

    assert (data["total_charges"] > 0).all()


def test_contract_categories_are_valid():
    data = load_data()

    expected = {"Month-to-month", "One year", "Two year"}

    assert set(data["contract"].unique()).issubset(expected)


def test_internet_service_categories_are_valid():
    data = load_data()

    expected = {"Fiber optic", "DSL", "No internet"}

    assert set(data["internet_service"].unique()).issubset(expected)


def test_model_artifact_exists():
    assert MODEL_PATH.exists()


def test_model_can_be_loaded():
    model = joblib.load(MODEL_PATH)

    assert hasattr(model, "predict")
    assert hasattr(model, "predict_proba")


def test_model_prediction_is_binary():
    model = joblib.load(MODEL_PATH)
    data = load_data()

    sample = data.drop(
        columns=["customer_id", "churn"]
    ).head(5)

    predictions = model.predict(sample)

    assert len(predictions) == 5
    assert set(predictions).issubset({0, 1})


def test_model_probabilities_are_valid():
    model = joblib.load(MODEL_PATH)
    data = load_data()

    sample = data.drop(
        columns=["customer_id", "churn"]
    ).head(5)

    probabilities = model.predict_proba(sample)

    assert probabilities.shape == (5, 2)
    assert (probabilities >= 0).all()
    assert (probabilities <= 1).all()


def test_model_probabilities_sum_to_one():
    model = joblib.load(MODEL_PATH)
    data = load_data()

    sample = data.drop(
        columns=["customer_id", "churn"]
    ).head(5)

    probabilities = model.predict_proba(sample)

    assert abs(probabilities.sum(axis=1) - 1).max() < 1e-9


def test_model_comparison_report_exists():
    assert (REPORTS_DIR / "model_comparison.csv").exists()


def test_model_comparison_contains_both_models():
    comparison = pd.read_csv(
        REPORTS_DIR / "model_comparison.csv"
    )

    assert len(comparison) == 2
    assert {"accuracy", "precision", "recall", "f1_score", "roc_auc"}.issubset(
        comparison.columns
    )


def test_feature_importance_report_exists():
    assert (REPORTS_DIR / "feature_importance.csv").exists()


def test_classification_report_exists():
    assert (REPORTS_DIR / "classification_report.json").exists()


def test_eda_visualizations_exist():
    expected_files = [
        "churn_distribution.png",
        "churn_by_contract.png",
        "churn_by_internet_service.png",
        "monthly_charges_distribution.png",
        "churn_by_tenure.png",
    ]

    for filename in expected_files:
        assert (REPORTS_DIR / filename).exists()


def test_model_visualizations_exist():
    expected_files = [
        "confusion_matrix.png",
        "feature_importance.png",
    ]

    for filename in expected_files:
        assert (REPORTS_DIR / filename).exists()


def test_feature_importance_has_coefficients():
    importance = pd.read_csv(
        REPORTS_DIR / "feature_importance.csv"
    )

    assert len(importance) > 0
    assert "coefficient" in importance.columns
    assert importance["coefficient"].notna().all()


def test_dashboard_file_exists():
    assert (BASE_DIR / "src" / "dashboard.py").exists()


def test_dataset_has_expected_churn_distribution():
    data = load_data()

    churn_rate = data["churn"].mean()

    assert 0.30 < churn_rate < 0.60