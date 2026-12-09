
"""Day 18: Generate a multi-sheet Excel clustering report."""

import json
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
CHART_DIR = BASE_DIR / "charts"

REPORT_PATH = OUTPUT_DIR / "Day18_Unsupervised_Machine_Learning_Report.xlsx"


def load_json(filename):
    path = OUTPUT_DIR / filename

    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_csv(filename):
    path = OUTPUT_DIR / filename

    if not path.exists():
        raise FileNotFoundError(f"Required report input missing: {path}")

    return pd.read_csv(path)


def create_executive_summary():
    kmeans = load_json("clustering_summary.json")
    advanced = load_json("advanced_clustering_summary.json")
    dbscan = load_json("dbscan_summary.json")

    kmeans_comparison = load_csv("kmeans_model_comparison.csv")
    hierarchical = load_csv("hierarchical_model_comparison.csv")
    dbscan_results = load_csv("dbscan_model_comparison.csv")

    best_kmeans = kmeans_comparison.loc[
        kmeans_comparison["n_clusters"] == kmeans["selected_cluster_count"]
    ].iloc[0]

    best_hierarchical = hierarchical.loc[
        hierarchical["n_clusters"]
        == advanced["hierarchical_best_cluster_count"]
    ].iloc[0]

    best_dbscan = dbscan_results.loc[
        dbscan_results["experiment"] == dbscan["best_experiment"]
    ].iloc[0]

    summary = [
        ["DAY 18 — UNSUPERVISED MACHINE LEARNING", ""],
        ["Project", "Retail Transaction Segmentation"],
        ["Business objective", "Discover patterns among retail transactions"],
        ["Dataset transactions", kmeans["dataset_rows"]],
        ["Engineered features", kmeans["feature_count"]],
        ["", ""],
        ["K-MEANS RESULTS", ""],
        ["Selected cluster count", kmeans["selected_cluster_count"]],
        ["Silhouette score", float(best_kmeans["silhouette_score"])],
        ["Davies-Bouldin score", float(best_kmeans["davies_bouldin_score"])],
        ["", ""],
        ["HIERARCHICAL RESULTS", ""],
        ["Selected cluster count", advanced["hierarchical_best_cluster_count"]],
        ["Silhouette score", float(best_hierarchical["silhouette_score"])],
        ["Davies-Bouldin score", float(best_hierarchical["davies_bouldin_score"])],
        ["", ""],
        ["DBSCAN RESULTS", ""],
        ["Best tested eps", dbscan["best_eps"]],
        ["Best min_samples", dbscan["best_min_samples"]],
        ["Detected clusters", dbscan["best_cluster_count"]],
        ["Noise percentage", dbscan["best_noise_percentage"]],
        ["Silhouette score (non-noise)", dbscan["best_silhouette_score"]],
        ["Davies-Bouldin score (non-noise)", dbscan["best_davies_bouldin_score"]],
        ["", ""],
        ["PCA RESULTS", ""],
        ["PC1 variance explained", advanced["pca_pc1_explained_variance"]],
        ["PC2 variance explained", advanced["pca_pc2_explained_variance"]],
        ["Combined variance explained", advanced["pca_total_explained_variance"]],
        ["", ""],
        ["KEY FINDINGS", ""],
        ["Finding 1", "K-Means selected four clusters by highest tested silhouette."],
        ["Finding 2", "DBSCAN produced 44 clusters and 13.38% noise in its best silhouette experiment."],
        ["Finding 3", "Hierarchical clustering selected eight clusters by silhouette."],
        ["Finding 4", "The first two PCA components explain approximately 24.01% of variance."],
        ["Interpretation", "Cluster quality metrics do not independently establish business usefulness."],
        ["Limitation", "Synthetic retail data; results may not generalize to real retail operations."],
    ]

    return pd.DataFrame(summary, columns=["Metric", "Result"])


def create_methodology():
    rows = [
        ["Component", "Methodology"],
        ["Dataset", "5,000 retail transactions with 17 original columns"],
        ["Feature preparation", "Numeric features, one-hot categorical encoding and date features"],
        ["Feature scaling", "StandardScaler"],
        ["K-Means", "Tested cluster counts from 2 through 8"],
        ["Hierarchical", "Agglomerative clustering using Ward linkage, 2 through 8 clusters"],
        ["DBSCAN", "12 combinations of eps and min_samples"],
        ["DBSCAN eps", "2.0965, 2.2064, 2.3390, 2.5307"],
        ["DBSCAN min_samples", "5, 10, 15"],
        ["Evaluation", "Silhouette score and Davies-Bouldin index"],
        ["PCA", "Two principal components for visualization"],
        ["Random state", "42 for K-Means"],
        ["Excluded identifiers", "order_id"],
        ["Excluded outcome fields", "gross_revenue, net_revenue, cost, profit"],
        ["Other excluded fields", "delivery_days, satisfaction_score, is_returned"],
        ["Interpretation", "DBSCAN noise observations are labelled -1"],
        ["Caution", "DBSCAN metrics are calculated only on non-noise observations"],
        ["Caution", "PCA two-dimensional visualization retains only 24.01% of variance"],
    ]

    return pd.DataFrame(rows[1:], columns=rows[0])


def generate_report():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sheets = {
        "Executive Summary": create_executive_summary(),
        "KMeans Comparison": load_csv("kmeans_model_comparison.csv"),
        "Hierarchical": load_csv("hierarchical_model_comparison.csv"),
        "DBSCAN Experiments": load_csv("dbscan_model_comparison.csv"),
        "Business Profiles": load_csv("kmeans_cluster_business_profiles.csv"),
        "Categorical Profiles": load_csv("kmeans_cluster_categorical_profiles.csv"),
        "KMeans Assignments": load_csv("transaction_cluster_assignments.csv"),
        "DBSCAN Assignments": load_csv("dbscan_transaction_assignments.csv"),
        "PCA Projection": load_csv("pca_transaction_projection.csv"),
        "Methodology": create_methodology(),
    }

    with pd.ExcelWriter(REPORT_PATH, engine="openpyxl") as writer:
        for sheet_name, dataframe in sheets.items():
            dataframe.to_excel(
                writer,
                sheet_name=sheet_name,
                index=False,
            )

    workbook = load_workbook(REPORT_PATH)

    header_fill = PatternFill(
        fill_type="solid",
        fgColor="1F4E78",
    )

    for worksheet in workbook.worksheets:
        worksheet.freeze_panes = "A2"
        worksheet.auto_filter.ref = worksheet.dimensions

        for cell in worksheet[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF",
                size=11,
            )
            cell.fill = header_fill
            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
                wrap_text=True,
            )

        for column_cells in worksheet.columns:
            column_letter = get_column_letter(column_cells[0].column)

            max_length = max(
                len(str(cell.value)) if cell.value is not None else 0
                for cell in column_cells
            )

            worksheet.column_dimensions[column_letter].width = min(
                max(max_length + 2, 14),
                48,
            )

        worksheet.row_dimensions[1].height = 30

    # Apply heatmap formatting to model-comparison metric columns.
    for sheet_name in [
        "KMeans Comparison",
        "Hierarchical",
        "DBSCAN Experiments",
    ]:
        worksheet = workbook[sheet_name]

        headers = {
            cell.value: cell.column
            for cell in worksheet[1]
        }

        for metric in ["silhouette_score", "davies_bouldin_score"]:
            if metric in headers:
                column = get_column_letter(headers[metric])

                worksheet.conditional_formatting.add(
                    f"{column}2:{column}{worksheet.max_row}",
                    ColorScaleRule(
                        start_type="min",
                        start_color="F8696B",
                        mid_type="percentile",
                        mid_value=50,
                        mid_color="FFEB84",
                        end_type="max",
                        end_color="63BE7B",
                    ),
                )

    workbook.save(REPORT_PATH)

    print("=" * 65)
    print("DAY 18 — EXCEL REPORT GENERATED")
    print("=" * 65)
    print(f"Workbook: {REPORT_PATH}")
    print(f"Worksheets: {len(sheets)}")

    for sheet_name in sheets:
        print(f"Created sheet: {sheet_name}")

    print(f"\nFile size: {REPORT_PATH.stat().st_size:,} bytes")

    return REPORT_PATH


if __name__ == "__main__":
    generate_report()
