
# ==========================================
# TRENDORA - MAIN EXECUTION FILE
# Intelligent Pattern Discovery and Analytics
# ==========================================

from src.data_understanding import run_data_understanding
from src.data_cleaning import clean_dataset

from src.data_analysis import (
    analyze_bank_data,
    analyze_customer_data,
    analyze_transaction_data
)

from src.branch_analysis import analyze_branch_performance
from src.customer_analysis import analyze_customer_performance
from src.transaction_analysis import analyze_transaction_performance

from src.pattern_discovery import discover_patterns
from src.visualization import create_visualizations
from src.generate_reports import generate_report


def main():

    print("\n" + "=" * 55)
    print("                 TRENDORA")
    print("     INTELLIGENT BANKING ANALYTICS SYSTEM")
    print("=" * 55)

    # STEP 1: DATA UNDERSTANDING
    print("\nSTEP 1: DATA UNDERSTANDING")
    run_data_understanding()

    # STEP 2: DATA CLEANING
    print("\nSTEP 2: DATA CLEANING")

    clean_dataset("bank_data.csv")
    clean_dataset("customer_data.csv")
    clean_dataset("transaction_data.csv")

    # STEP 3: GENERAL DATA ANALYSIS
    print("\nSTEP 3: DATA ANALYSIS")

    analyze_bank_data()
    analyze_customer_data()
    analyze_transaction_data()

    # STEP 4: BRANCH ANALYSIS
    print("\nSTEP 4: BRANCH PERFORMANCE ANALYSIS")
    analyze_branch_performance()

    # STEP 5: CUSTOMER ANALYSIS
    print("\nSTEP 5: CUSTOMER ANALYSIS")
    analyze_customer_performance()

    # STEP 6: TRANSACTION ANALYSIS
    print("\nSTEP 6: TRANSACTION ANALYSIS")
    analyze_transaction_performance()

    # STEP 7: PATTERN DISCOVERY
    print("\nSTEP 7: PATTERN DISCOVERY")
    discover_patterns()

    # STEP 8: VISUALIZATION
    print("\nSTEP 8: DATA VISUALIZATION")
    create_visualizations()

    # STEP 9: REPORT GENERATION
    print("\nSTEP 9: REPORT GENERATION")
    generate_report()

    print("\n" + "=" * 55)
    print("       TRENDORA EXECUTION COMPLETED!")
    print("=" * 55)


if __name__ == "__main__":
    main()
