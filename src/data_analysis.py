
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Processed dataset folder
DATA_PATH = PROJECT_DIR / "dataset" / "processed"


def load_dataset(file_name):
    file_path = DATA_PATH / file_name

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return None

    return pd.read_csv(file_path)


def analyze_dataset(df, dataset_name):

    print("\n" + "=" * 50)
    print(f"{dataset_name} ANALYSIS")
    print("=" * 50)

    print("\nDataset Shape:")
    print(df.shape)

    print("\nStatistical Summary:")
    print(df.describe(include="all"))

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Records:")
    print(df.duplicated().sum())


def analyze_bank_data():
    df = load_dataset("bank_data_cleaned.csv")

    if df is not None:
        analyze_dataset(df, "BANK")

        if "City" in df.columns and "Firm_Revenue" in df.columns:
            print("\nRevenue by City:")
            print(
                df.groupby("City")["Firm_Revenue"]
                .sum()
                .sort_values(ascending=False)
            )


def analyze_customer_data():
    df = load_dataset("customer_data_cleaned.csv")

    if df is not None:
        analyze_dataset(df, "CUSTOMER")

        if "Customer_Type" in df.columns:
            print("\nCustomer Type Distribution:")
            print(df["Customer_Type"].value_counts())


def analyze_transaction_data():
    df = load_dataset("transaction_data_cleaned.csv")

    if df is not None:
        analyze_dataset(df, "TRANSACTION")

        if "Account_Type" in df.columns:
            print("\nAccount Type Distribution:")
            print(df["Account_Type"].value_counts())

        if "Investment_Type" in df.columns:
            print("\nInvestment Type Distribution:")
            print(df["Investment_Type"].value_counts())

        if "Transaction_Amount" in df.columns:
            print("\nTransaction Amount Summary:")
            print(df["Transaction_Amount"].describe())


if __name__ == "__main__":

    analyze_bank_data()
    analyze_customer_data()
    analyze_transaction_data()

    print("\nData Analysis Completed Successfully!")
