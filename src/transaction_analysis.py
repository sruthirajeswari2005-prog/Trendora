
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
DATA_PATH = PROJECT_DIR / "dataset" / "processed"

# Output folder
OUTPUT_PATH = PROJECT_DIR / "outputs"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)


def analyze_transaction_performance():

    file_path = DATA_PATH / "transaction_data_cleaned.csv"

    if not file_path.exists():
        print("Transaction dataset not found. Run data cleaning first.")
        return

    df = pd.read_csv(file_path)

    print("\n========== TRANSACTION ANALYSIS ==========")

    # Total transactions
    total_transactions = df["Transaction_ID"].nunique()
    print("\nTotal Transactions:", total_transactions)

    # Total transaction amount
    if "Transaction_Amount" in df.columns:
        print(
            "\nTotal Transaction Amount:",
            df["Transaction_Amount"].sum()
        )

        print("\nTransaction Amount Summary:")
        print(df["Transaction_Amount"].describe())

    # Total balance
    if "Total_Balance" in df.columns:
        print("\nTotal Balance:", df["Total_Balance"].sum())

    # Investment analysis
    if "Investment_Amount" in df.columns:
        print("\nTotal Investment:", df["Investment_Amount"].sum())

    if "Investment_Type" in df.columns:
        investment = df.groupby("Investment_Type")[
            "Investment_Amount"
        ].sum().sort_values(ascending=False)

        print("\nInvestment by Type:")
        print(investment)

        investment.to_csv(
            OUTPUT_PATH / "investment_analysis.csv"
        )

    # Account type analysis
    if "Account_Type" in df.columns:
        account = df["Account_Type"].value_counts()

        print("\nAccount Type Distribution:")
        print(account)

        account.to_csv(
            OUTPUT_PATH / "account_type_analysis.csv"
        )

    # Monthly transaction analysis
    if "Transaction_Date" in df.columns:

        df["Transaction_Date"] = pd.to_datetime(
            df["Transaction_Date"], errors="coerce"
        )

        df["Month"] = df["Transaction_Date"].dt.to_period("M")

        monthly = df.groupby("Month")[
            "Transaction_Amount"
        ].sum()

        print("\nMonthly Transaction Trend:")
        print(monthly)

        monthly.to_csv(
            OUTPUT_PATH / "monthly_transaction_analysis.csv"
        )

    print("\nTransaction Analysis Completed Successfully!")


if __name__ == "__main__":
    analyze_transaction_performance()
