"""
Dataset Downloader & Generator
==============================
Downloads external CSVs and generates synthetic datasets used across the project.
Run this script once to set up all datasets.
"""

import os
import numpy as np
import pandas as pd
from sklearn.datasets import (
    load_iris, load_wine, load_breast_cancer,
    load_diabetes, fetch_california_housing, load_digits
)

DATASET_DIR = os.path.dirname(os.path.abspath(__file__))


def save_sklearn_dataset(loader, filename, is_fetch=False):
    """Save a sklearn dataset to CSV."""
    filepath = os.path.join(DATASET_DIR, filename)
    if os.path.exists(filepath):
        print(f"  [SKIP] {filename} already exists.")
        return

    data = loader()
    df = pd.DataFrame(data.data, columns=data.feature_names)
    df["target"] = data.target
    df.to_csv(filepath, index=False)
    print(f"  [OK]   {filename} ({len(df)} rows, {len(df.columns)} cols)")


def generate_mall_customers(filename="mall_customers.csv"):
    """Generate a synthetic Mall Customers dataset for clustering."""
    filepath = os.path.join(DATASET_DIR, filename)
    if os.path.exists(filepath):
        print(f"  [SKIP] {filename} already exists.")
        return

    np.random.seed(42)
    n = 200

    customer_id = np.arange(1, n + 1)
    gender = np.random.choice(["Male", "Female"], size=n)
    age = np.random.randint(18, 70, size=n)

    # Create clusters in income/spending space
    clusters = [
        (15, 39, 10, 10),   # low income, low spending
        (15, 81, 10, 10),   # low income, high spending
        (85, 17, 10, 8),    # high income, low spending
        (86, 82, 10, 10),   # high income, high spending
        (55, 50, 15, 15),   # middle
    ]

    annual_income = []
    spending_score = []
    per_cluster = n // len(clusters)

    for mean_inc, mean_spend, std_inc, std_spend in clusters:
        annual_income.extend(
            np.clip(np.random.normal(mean_inc, std_inc, per_cluster), 1, 137).astype(int)
        )
        spending_score.extend(
            np.clip(np.random.normal(mean_spend, std_spend, per_cluster), 1, 99).astype(int)
        )

    df = pd.DataFrame({
        "CustomerID": customer_id,
        "Gender": gender,
        "Age": age,
        "Annual Income (k$)": annual_income,
        "Spending Score (1-100)": spending_score
    })
    df.to_csv(filepath, index=False)
    print(f"  [OK]   {filename} ({len(df)} rows, {len(df.columns)} cols)")


def generate_auto_insurance(filename="auto_insurance.csv"):
    """Generate a synthetic auto insurance dataset for regression."""
    filepath = os.path.join(DATASET_DIR, filename)
    if os.path.exists(filepath):
        print(f"  [SKIP] {filename} already exists.")
        return

    np.random.seed(42)
    n = 63
    claims = np.random.randint(0, 125, size=n)
    payment = claims * 3.4 + np.random.normal(0, 20, size=n)
    payment = np.clip(payment, 0, None)

    df = pd.DataFrame({"Claims": claims, "Payment": np.round(payment, 2)})
    df.to_csv(filepath, index=False)
    print(f"  [OK]   {filename} ({len(df)} rows, {len(df.columns)} cols)")


if __name__ == "__main__":
    print("=" * 60)
    print("DATASET SETUP")
    print("=" * 60)

    print("\n[*] Saving sklearn built-in datasets...")
    save_sklearn_dataset(load_iris, "iris.csv")
    save_sklearn_dataset(load_wine, "wine.csv")
    save_sklearn_dataset(load_breast_cancer, "breast_cancer.csv")
    save_sklearn_dataset(load_diabetes, "diabetes.csv")
    save_sklearn_dataset(fetch_california_housing, "california_housing.csv", is_fetch=True)
    save_sklearn_dataset(load_digits, "digits.csv")

    print("\n[*] Generating synthetic datasets...")
    generate_mall_customers()
    generate_auto_insurance()

    print("\n[OK] All datasets ready!")
    print("=" * 60)
