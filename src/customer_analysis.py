
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset path
DATA_PATH = PROJECT_DIR / "dataset" / "processed"

# Output folder
OUTPUT_PATH = PROJECT_DIR / "outputs"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)


def analyze_customer_performance():

    file_path = DATA_PATH / "customer_data_cleaned.csv"

    if not file_path.exists():
        print("Customer dataset not found. Run data cleaning first.")
        return

    df = pd.read_csv(file_path)

    print("\n========== CUSTOMER ANALYSIS ==========")

    # Total customers
    print("\nTotal Customers:", df["Customer_ID"].nunique())

    # Customer distribution by type
    if "Customer_Type" in df.columns:
        customer_type = df["Customer_Type"].value_counts()

        print("\nCustomer Distribution by Type:")
        print(customer_type)

        customer_type.to_csv(
            OUTPUT_PATH / "customer_type_distribution.csv"
        )

    # Customer distribution by city
    if "City" in df.columns:
        city_distribution = df["City"].value_counts()

        print("\nCustomers by City:")
        print(city_distribution)

        city_distribution.to_csv(
            OUTPUT_PATH / "customer_city_distribution.csv"
        )

    # Customer distribution by region
    if "Region" in df.columns:
        region_distribution = df["Region"].value_counts()

        print("\nCustomers by Region:")
        print(region_distribution)

        region_distribution.to_csv(
            OUTPUT_PATH / "customer_region_distribution.csv"
        )

    # Age analysis
    if "Age" in df.columns:
        print("\nCustomer Age Summary:")
        print(df["Age"].describe())

    print("\nCustomer Analysis Completed Successfully!")


if __name__ == "__main__":
    analyze_customer_performance()
