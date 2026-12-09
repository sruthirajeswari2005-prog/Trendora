
import pandas as pd
from pathlib import Path

# Get the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
RAW_DATA_PATH = PROJECT_DIR / "dataset" / "raw"

# Dataset files
bank_file = RAW_DATA_PATH / "bank_data.csv"
customer_file = RAW_DATA_PATH / "customer_data.csv"
transaction_file = RAW_DATA_PATH / "transaction_data.csv"


def understand_dataset(file_path, dataset_name):

    print(f"\n{'=' * 50}")
    print(f"{dataset_name} DATASET")
    print(f"{'=' * 50}")

    if not file_path.exists():
        print(f"File not found: {file_path}")
        return

    # Load dataset
    df = pd.read_csv(file_path)

    # Display first five records
    print("\nFirst 5 Records:")
    print(df.head())

    # Dataset dimensions
    print("\nDataset Shape:")
    print(df.shape)

    # Column information
    print("\nColumn Names:")
    print(df.columns.tolist())

    # Data types
    print("\nData Types:")
    print(df.dtypes)

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Duplicate records
    print("\nDuplicate Records:")
    print(df.duplicated().sum())

    print(f"\n{dataset_name} Dataset Understanding Completed!")


def run_data_understanding():

    understand_dataset(bank_file, "BANK")
    understand_dataset(customer_file, "CUSTOMER")
    understand_dataset(transaction_file, "TRANSACTION")

    print("\nAll Dataset Understanding Completed Successfully!")


if __name__ == "__main__":
    run_data_understanding()

