
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# TRENDORA - DATA VISUALIZATION
# Intelligent Pattern Discovery and Analytics
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = PROJECT_DIR / "dataset" / "processed"
OUTPUT_PATH = PROJECT_DIR / "visualizations"

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)

# Professional colour theme
sns.set_theme(style="whitegrid")

PRIMARY = "#17365D"
SECONDARY = "#16A6A0"
HIGHLIGHT = "#F2B84B"
BACKGROUND = "#F3F6FA"


def save_chart(filename):
    """Save the current chart."""
    plt.tight_layout()
    plt.savefig(
        OUTPUT_PATH / filename,
        dpi=300,
        bbox_inches="tight",
        facecolor="white"
    )
    plt.close()
    print(f"Chart saved: {filename}")


def load_data(filename):
    """Load a cleaned CSV dataset."""
    file_path = DATA_PATH / filename

    if not file_path.exists():
        print(f"Dataset not found: {filename}")
        return None

    return pd.read_csv(file_path)


# ==========================================
# 1. BRANCH PERFORMANCE VISUALIZATION
# ==========================================

def visualize_branch_performance():

    df = load_data("bank_data_cleaned.csv")

    if df is None:
        return

    print("\nCreating Branch Performance Charts...")

    if {"City", "Firm_Revenue"}.issubset(df.columns):

        revenue = df.groupby("City")[
            "Firm_Revenue"
        ].sum().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))

        sns.barplot(
            x=revenue.index,
            y=revenue.values,
            color=PRIMARY
        )

        plt.title(
            "Branch Revenue by City",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("City")
        plt.ylabel("Total Revenue")
        plt.xticks(rotation=30)

        save_chart("branch_revenue.png")

    if {"City", "Expenses"}.issubset(df.columns):

        expenses = df.groupby("City")[
            "Expenses"
        ].sum().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))

        sns.barplot(
            x=expenses.index,
            y=expenses.values,
            color=SECONDARY
        )

        plt.title(
            "Branch Expenses by City",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("City")
        plt.ylabel("Total Expenses")
        plt.xticks(rotation=30)

        save_chart("branch_expenses.png")


    if {"City", "Profit_Margin"}.issubset(df.columns):

        profit = df.groupby("City")[
            "Profit_Margin"
        ].mean().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))

        sns.barplot(
            x=profit.index,
            y=profit.values,
            color=HIGHLIGHT
        )

        plt.title(
            "Average Profit Margin by City",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("City")
        plt.ylabel("Average Profit Margin")
        plt.xticks(rotation=30)

        save_chart("branch_profit_margin.png")


# ==========================================
# 2. CUSTOMER ANALYSIS VISUALIZATION
# ==========================================

def visualize_customer_analysis():

    df = load_data("customer_data_cleaned.csv")

    if df is None:
        return

    print("\nCreating Customer Analysis Charts...")

    if "Customer_Type" in df.columns:

        customer_type = df[
            "Customer_Type"
        ].value_counts()

        plt.figure(figsize=(8, 8))

        plt.pie(
            customer_type.values,
            labels=customer_type.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=sns.color_palette("Set2")
        )

        plt.title(
            "Customer Type Distribution",
            fontsize=16,
            fontweight="bold"
        )

        save_chart("customer_type_distribution.png")


    if "Region" in df.columns:

        region = df["Region"].value_counts()

        plt.figure(figsize=(9, 6))

        sns.barplot(
            x=region.index,
            y=region.values,
            color=PRIMARY
        )

        plt.title(
            "Customer Distribution by Region",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Region")
        plt.ylabel("Number of Customers")
        plt.xticks(rotation=30)

        save_chart("customer_region_distribution.png")


    if "Age" in df.columns:

        age = pd.to_numeric(df["Age"], errors="coerce").dropna()

        plt.figure(figsize=(10, 6))

        sns.histplot(
            age,
            bins=10,
            kde=True,
            color=SECONDARY
        )

        plt.title(
            "Customer Age Distribution",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Customer Age")
        plt.ylabel("Number of Customers")

        save_chart("customer_age_distribution.png")


# ==========================================
# 3. TRANSACTION ANALYSIS VISUALIZATION
# ==========================================

def visualize_transaction_analysis():

    df = load_data("transaction_data_cleaned.csv")

    if df is None:
        return

    print("\nCreating Transaction Analysis Charts...")

    if {"Investment_Type", "Investment_Amount"}.issubset(df.columns):

        investment = df.groupby("Investment_Type")[
            "Investment_Amount"
        ].sum().sort_values(ascending=False)

        plt.figure(figsize=(10, 6))

        sns.barplot(
            x=investment.index,
            y=investment.values,
            color=PRIMARY
        )

        plt.title(
            "Investment Amount by Type",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Investment Type")
        plt.ylabel("Investment Amount")
        plt.xticks(rotation=30)

        save_chart("investment_by_type.png")


    if "Transaction_Amount" in df.columns:

        amount = pd.to_numeric(
            df["Transaction_Amount"],
            errors="coerce"
        ).dropna()

        plt.figure(figsize=(10, 6))

        sns.histplot(
            amount,
            bins=20,
            kde=True,
            color=SECONDARY
        )

        plt.title(
            "Transaction Amount Distribution",
            fontsize=16,
            fontweight="bold"
        )

        plt.xlabel("Transaction Amount")
        plt.ylabel("Transaction Frequency")

        save_chart("transaction_amount_distribution.png")


    if {"Transaction_Date", "Transaction_Amount"}.issubset(df.columns):

        df["Transaction_Date"] = pd.to_datetime(
            df["Transaction_Date"],
            errors="coerce"
        )

        monthly = (
            df.dropna(subset=["Transaction_Date"])
            .set_index("Transaction_Date")
            ["Transaction_Amount"]
            .resample("MS")
            .sum()
        )

        if not monthly.empty:

            plt.figure(figsize=(11, 6))

            plt.plot(
                monthly.index,
                monthly.values,
                color=SECONDARY,
                marker="o",
                linewidth=2
            )

            plt.title(
                "Monthly Transaction Amount Trend",
                fontsize=16,
                fontweight="bold"
            )

            plt.xlabel("Month")
            plt.ylabel("Transaction Amount")
            plt.xticks(rotation=30)

            save_chart("monthly_transaction_trend.png")


# ==========================================
# 4. UNUSUAL PATTERN VISUALIZATION
# ==========================================

def visualize_unusual_patterns():

    file_path = OUTPUT_PATH / "transaction_pattern_analysis.csv"

    if not file_path.exists():
        print("\nPattern analysis file not found.")
        print("Run pattern_discovery.py first.")
        return

    df = pd.read_csv(file_path)

    print("\nCreating Unusual Pattern Charts...")

    if "Pattern_Status" in df.columns:

        pattern_counts = df[
            "Pattern_Status"
        ].value_counts()

        plt.figure(figsize=(8, 8))

        plt.pie(
            pattern_counts.values,
            labels=pattern_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=[SECONDARY, HIGHLIGHT]
        )

        plt.title(
            "Normal vs Unusual Transaction Patterns",
            fontsize=15,
            fontweight="bold"
        )

        save_chart("unusual_pattern_distribution.png")


    if {
        "Transaction_Amount",
        "Pattern_Status"
    }.issubset(df.columns):

        plt.figure(figsize=(10, 6))

        sns.boxplot(
            data=df,
            x="Pattern_Status",
            y="Transaction_Amount",
            hue="Pattern_Status",
            palette={
                "Normal": SECONDARY,
                "Unusual": HIGHLIGHT
            },
            legend=False
        )

        plt.title(
            "Transaction Amount Comparison",
            fontsize=15,
            fontweight="bold"
        )

        plt.xlabel("Pattern Status")
        plt.ylabel("Transaction Amount")

        save_chart("pattern_amount_comparison.png")


# ==========================================
# 5. RUN ALL VISUALIZATIONS
# ==========================================

def create_visualizations():

    print("\n" + "=" * 55)
    print("       TRENDORA DATA VISUALIZATION")
    print("=" * 55)

    visualize_branch_performance()

    visualize_customer_analysis()

    visualize_transaction_analysis()

    visualize_unusual_patterns()

    print("\n" + "=" * 55)
    print(" ALL VISUALIZATIONS COMPLETED SUCCESSFULLY!")
    print(" Output folder:", OUTPUT_PATH)
    print("=" * 55)


if __name__ == "__main__":
    create_visualizations()
