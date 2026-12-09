
import pandas as pd
from pathlib import Path
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Dataset folder
DATA_PATH = PROJECT_DIR / "dataset" / "processed"

# Output folder
OUTPUT_PATH = PROJECT_DIR / "outputs"
OUTPUT_PATH.mkdir(parents=True, exist_ok=True)


def discover_patterns():

    file_path = DATA_PATH / "transaction_data_cleaned.csv"

    if not file_path.exists():
        print("Transaction dataset not found. Run data cleaning first.")
        return

    df = pd.read_csv(file_path)

    print("\n========== PATTERN DISCOVERY ==========")

    # Select numeric features
    features = [
        "Transaction_Amount",
        "Total_Balance",
        "Investment_Amount"
    ]

    missing_columns = [
        column for column in features if column not in df.columns
    ]

    if missing_columns:
        print("Required columns missing:", missing_columns)
        return

    # Prepare data
    analysis_df = df[features].copy()

    for column in features:
        analysis_df[column] = pd.to_numeric(
            analysis_df[column], errors="coerce"
        )

    analysis_df = analysis_df.fillna(
        analysis_df.median()
    )

    # Standardize data
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(analysis_df)

    # Customer transaction segmentation
    kmeans = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["Transaction_Segment"] = kmeans.fit_predict(
        scaled_data
    )

    # Unusual transaction detection
    isolation_forest = IsolationForest(
        contamination=0.05,
        random_state=42
    )

    predictions = isolation_forest.fit_predict(scaled_data)

    df["Unusual_Pattern"] = predictions

    df["Pattern_Status"] = df["Unusual_Pattern"].map({
        1: "Normal",
        -1: "Unusual"
    })

    # Display results
    print("\nTransaction Segment Distribution:")
    print(df["Transaction_Segment"].value_counts().sort_index())

    print("\nPattern Detection Results:")
    print(df["Pattern_Status"].value_counts())

    # Save results
    output_file = OUTPUT_PATH / "transaction_pattern_analysis.csv"

    df.to_csv(output_file, index=False)

    print("\nPattern analysis saved successfully!")
    print("Output file:", output_file.name)


if __name__ == "__main__":
    discover_patterns()
