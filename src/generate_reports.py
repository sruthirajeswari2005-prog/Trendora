
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folders
DATA_PATH = PROJECT_DIR / "dataset" / "processed"
OUTPUT_PATH = PROJECT_DIR / "outputs"
REPORT_PATH = PROJECT_DIR / "reports"

REPORT_PATH.mkdir(parents=True, exist_ok=True)


def generate_report():

    print("\n========== TRENDORA ANALYTICS REPORT ==========")

    bank_file = DATA_PATH / "bank_data_cleaned.csv"
    customer_file = DATA_PATH / "customer_data_cleaned.csv"
    transaction_file = DATA_PATH / "transaction_data_cleaned.csv"

    required_files = [
        bank_file,
        customer_file,
        transaction_file
    ]

    if not all(file.exists() for file in required_files):
        print("Cleaned datasets are missing. Run data cleaning first.")
        return

    bank_df = pd.read_csv(bank_file)
    customer_df = pd.read_csv(customer_file)
    transaction_df = pd.read_csv(transaction_file)

    # Calculate KPIs
    total_revenue = bank_df["Firm_Revenue"].sum()
    total_customers = customer_df["Customer_ID"].nunique()
    total_transactions = transaction_df["Transaction_ID"].nunique()
    total_investment = transaction_df["Investment_Amount"].sum()

    # Generate report content
    report = f"""
TRENDORA
Intelligent Pattern Discovery and Analytics Dashboard

========================================
1. BANKING PERFORMANCE
========================================

Total Revenue: {total_revenue:,.2f}

Total Branch Records: {bank_df["Branch_ID"].nunique()}

========================================
2. CUSTOMER ANALYSIS
========================================

Total Customers: {total_customers}

Customer Distribution:

{customer_df["Customer_Type"].value_counts().to_string()}

========================================
3. TRANSACTION ANALYSIS
========================================

Total Transactions: {total_transactions}

Total Investment: {total_investment:,.2f}

Investment Distribution:

{transaction_df.groupby("Investment_Type")["Investment_Amount"].sum().to_string()}

========================================
4. UNUSUAL PATTERN ANALYSIS
========================================
"""

    # Add unusual pattern results if available
    pattern_file = OUTPUT_PATH / "transaction_pattern_analysis.csv"

    if pattern_file.exists():

        pattern_df = pd.read_csv(pattern_file)

        unusual_count = (
            pattern_df["Pattern_Status"] == "Unusual"
        ).sum()

        report += f"\nUnusual Transactions Detected: {unusual_count}\n"

    else:
        report += "\nPattern analysis has not been generated yet.\n"

    report += """
========================================
END OF TRENDORA REPORT
========================================
"""

    # Save report
    report_file = REPORT_PATH / "Trendora_Analytics_Report.txt"

    with open(report_file, "w", encoding="utf-8") as file:
        file.write(report)

    print(report)
    print("\nReport saved successfully!")
    print("Location:", report_file)


if __name__ == "__main__":
    generate_report()
