
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = PROJECT_DIR / "dataset" / "processed"

# Output path
OUTPUT_PATH = PROJECT_DIR / "outputs"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)


def analyze_branch_performance():

    file_path = DATA_PATH / "bank_data_cleaned.csv"

    if not file_path.exists():
        print("Bank dataset not found. Run data cleaning first.")
        return

    df = pd.read_csv(file_path)

    print("\n========== BRANCH PERFORMANCE ANALYSIS ==========")

    # Revenue by city
    revenue = df.groupby("City")["Firm_Revenue"].sum().sort_values(
        ascending=False
    )

    print("\nRevenue by City:")
    print(revenue)

    # Expenses by city
    expenses = df.groupby("City")["Expenses"].sum().sort_values(
        ascending=False
    )

    print("\nExpenses by City:")
    print(expenses)

    # Average profit margin by city
    profit = df.groupby("City")["Profit_Margin"].mean().sort_values(
        ascending=False
    )

    print("\nAverage Profit Margin by City:")
    print(profit)

    # Complete branch summary
    summary = df.groupby(["Branch_ID", "City", "Region"]).agg(
        Total_Revenue=("Firm_Revenue", "sum"),
        Total_Expenses=("Expenses", "sum"),
        Average_Profit_Margin=("Profit_Margin", "mean")
    ).reset_index()

    # Save results
    summary.to_csv(
        OUTPUT_PATH / "branch_performance_analysis.csv",
        index=False
    )

    print("\nBranch analysis saved successfully!")
    print(summary.head())


if __name__ == "__main__":
    analyze_branch_performance()
