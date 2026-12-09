
import pandas as pd
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folders
RAW_PATH = PROJECT_DIR / "dataset" / "raw"
PROCESSED_PATH = PROJECT_DIR / "dataset" / "processed"

# Create processed folder
PROCESSED_PATH.mkdir(parents=True, exist_ok=True)


def clean_dataset(file_name):

    input_file = RAW_PATH / file_name
    output_file = PROCESSED_PATH / file_name.replace(
        ".csv", "_cleaned.csv"
    )

    print(f"\nCleaning: {file_name}")

    if not input_file.exists():
        print(f"File not found: {input_file}")
        return

    df = pd.read_csv(input_file)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Handle missing values correctly
    for column in df.columns:

        if pd.api.types.is_numeric_dtype(df[column]):
            median_value = df[column].median()

            if pd.notna(median_value):
                df[column] = df[column].fillna(median_value)

        else:
            df[column] = df[column].fillna("Unknown")

    # Convert transaction date
    if "Transaction_Date" in df.columns:
        df["Transaction_Date"] = pd.to_datetime(
            df["Transaction_Date"], errors="coerce"
        )

    # Save cleaned dataset
    df.to_csv(output_file, index=False)

    print("Cleaned dataset saved:", output_file.name)
    print("Final shape:", df.shape)
    print("Remaining missing values:", df.isnull().sum().sum())


if __name__ == "__main__":

    clean_dataset("bank_data.csv")
    clean_dataset("customer_data.csv")
    clean_dataset("transaction_data.csv")

    print("\nAll datasets cleaned successfully!")

