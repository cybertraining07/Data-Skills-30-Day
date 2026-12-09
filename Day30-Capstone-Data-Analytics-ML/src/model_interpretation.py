from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "models" / "best_customer_churn_model.joblib"
OUTPUT_PATH = BASE_DIR / "reports" / "feature_importance.csv"
CHART_PATH = BASE_DIR / "reports" / "feature_importance.png"


def interpret_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Trained model not found: {MODEL_PATH}"
        )

    model = joblib.load(MODEL_PATH)

    classifier = model.named_steps["classifier"]
    preprocessor = model.named_steps["preprocessor"]

    feature_names = preprocessor.get_feature_names_out()
    coefficients = classifier.coef_[0]

    importance = pd.DataFrame({
        "feature": feature_names,
        "coefficient": coefficients,
    })

    importance["absolute_importance"] = (
        importance["coefficient"].abs()
    )

    importance["effect"] = np.where(
        importance["coefficient"] > 0,
        "Higher churn prediction",
        "Lower churn prediction",
    )

    importance = importance.sort_values(
        "absolute_importance",
        ascending=False,
    )

    importance.to_csv(OUTPUT_PATH, index=False)

    top_features = importance.head(15).sort_values(
        "coefficient"
    )

    plt.figure(figsize=(11, 7))

    plt.barh(
        top_features["feature"],
        top_features["coefficient"],
    )

    plt.axvline(0, linewidth=1)
    plt.title("Top 15 Customer Churn Predictors")
    plt.xlabel("Logistic Regression Coefficient")
    plt.ylabel("Customer Features")
    plt.tight_layout()

    plt.savefig(CHART_PATH, dpi=150)
    plt.close()

    print("\nMODEL INTERPRETATION RESULTS")
    print("=" * 60)

    print("\nTOP 10 CHURN PREDICTORS")
    print(
        importance.head(10)[
            ["feature", "coefficient", "effect"]
        ].to_string(index=False)
    )

    print("\nTOP 10 FACTORS ASSOCIATED WITH LOWER CHURN")
    print(
        importance.sort_values(
            "coefficient",
            ascending=True,
        ).head(10)[
            ["feature", "coefficient", "effect"]
        ].to_string(index=False)
    )

    print("\nMODEL INTERPRETATION COMPLETED")
    print(f"Feature report: {OUTPUT_PATH}")
    print(f"Feature chart: {CHART_PATH}")


if __name__ == "__main__":
    interpret_model()