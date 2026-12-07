
from day13_generate_data import generate_sales_data
from day13_analysis import main as run_analysis
from day13_forecasting import main as run_forecasting
from day13_visualizations import main as run_visualizations
from day13_excel_report import build_report


def main():
    print("\n" + "=" * 70)
    print("DAY 13: COMPLETE SALES FORECASTING PIPELINE")
    print("=" * 70)

    print("\nSTEP 1: GENERATING SALES DATA")
    generate_sales_data()

    print("\nSTEP 2: TIME SERIES ANALYSIS")
    run_analysis()

    print("\nSTEP 3: SALES FORECASTING")
    run_forecasting()

    print("\nSTEP 4: GENERATING VISUALIZATIONS")
    run_visualizations()

    print("\nSTEP 5: BUILDING EXCEL REPORT")
    build_report()

    print("\n" + "=" * 70)
    print("DAY 13 PIPELINE COMPLETED SUCCESSFULLY")
    print("=" * 70)


if __name__ == "__main__":
    main()
