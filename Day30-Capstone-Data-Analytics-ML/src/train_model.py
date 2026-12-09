import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
    ConfusionMatrixDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = BASE_DIR / "data" / "customer_churn.csv"
MODEL_DIR = BASE_DIR / "models"
REPORT_DIR = BASE_DIR / "reports"

TARGET = "churn"
RANDOM_STATE = 42


def load_data():
    return pd.read_csv(DATA_PATH)


def build_preprocessor(numeric_features, categorical_features):
    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore")),
    ])

    return ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features),
    ])


def evaluate_model(name, model, x_test, y_test):
    predictions = model.predict(x_test)
    probabilities = model.predict_proba(x_test)[:, 1]

    return {
        "model": name,
        "accuracy": round(accuracy_score(y_test, predictions), 4),
        "precision": round(
            precision_score(y_test, predictions, zero_division=0), 4
        ),
        "recall": round(
            recall_score(y_test, predictions, zero_division=0), 4
        ),
        "f1_score": round(
            f1_score(y_test, predictions, zero_division=0), 4
        ),
        "roc_auc": round(roc_auc_score(y_test, probabilities), 4),
    }


def run_training():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    data = load_data()

    # Customer ID is an identifier, not a predictive feature.
    x = data.drop(columns=[TARGET, "customer_id"])
    y = data[TARGET]

    numeric_features = x.select_dtypes(
        include=["int64", "float64"]
    ).columns.tolist()

    categorical_features = x.select_dtypes(
        include=["object"]
    ).columns.tolist()

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    models = {
        "Logistic Regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=RANDOM_STATE,
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=250,
            max_depth=12,
            min_samples_split=5,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
    }

    results = []
    trained_models = {}

    for name, classifier in models.items():
        print(f"\nTraining {name}...")

        pipeline = Pipeline([
            (
                "preprocessor",
                build_preprocessor(
                    numeric_features,
                    categorical_features,
                ),
            ),
            ("classifier", classifier),
        ])

        pipeline.fit(x_train, y_train)

        trained_models[name] = pipeline

        results.append(
            evaluate_model(name, pipeline, x_test, y_test)
        )

    results_df = pd.DataFrame(results)
    results_df = results_df.sort_values(
        by="roc_auc",
        ascending=False,
    )

    best_name = results_df.iloc[0]["model"]
    best_model = trained_models[best_name]

    joblib.dump(
        best_model,
        MODEL_DIR / "best_customer_churn_model.joblib",
    )

    results_df.to_csv(
        REPORT_DIR / "model_comparison.csv",
        index=False,
    )

    predictions = best_model.predict(x_test)

    report = classification_report(
        y_test,
        predictions,
        target_names=["Retained", "Churned"],
        output_dict=True,
        zero_division=0,
    )

    with open(
        REPORT_DIR / "classification_report.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(report, file, indent=4)

    matrix = confusion_matrix(y_test, predictions)

    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=["Retained", "Churned"],
    )

    display.plot(cmap="Blues", values_format="d")
    plt.title(f"Confusion Matrix — {best_name}")
    plt.tight_layout()

    plt.savefig(
        REPORT_DIR / "confusion_matrix.png",
        dpi=150,
    )
    plt.close()

    print("\nMODEL COMPARISON RESULTS")
    print("=" * 65)
    print(results_df.to_string(index=False))

    print("\nBEST MODEL")
    print(f"Selected model: {best_name}")

    print("\nCLASSIFICATION REPORT")
    print(classification_report(
        y_test,
        predictions,
        target_names=["Retained", "Churned"],
        zero_division=0,
    ))

    print("\nMODEL TRAINING COMPLETED")
    print(f"Training customers: {len(x_train)}")
    print(f"Testing customers: {len(x_test)}")
    print(f"Saved model: {MODEL_DIR / 'best_customer_churn_model.joblib'}")
    print(f"Reports: {REPORT_DIR}")


if __name__ == "__main__":
    run_training()