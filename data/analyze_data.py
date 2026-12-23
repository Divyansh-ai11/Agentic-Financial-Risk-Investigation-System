
import pandas as pd
from pathlib import Path

# Find the dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "transactions.csv"

# Load CSV into a DataFrame
df = pd.read_csv(DATA_FILE)

# 1. Display first five transactions
print("\n--- FIRST FIVE TRANSACTIONS ---")
print(df.head())

# 2. Display dataset dimensions
print("\n--- DATASET SHAPE ---")
print(df.shape)

# 3. Display column information
print("\n--- DATASET INFORMATION ---")
df.info()

# 4. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Check duplicate transactions
print("\n--- DUPLICATE TRANSACTIONS ---")
print(df["transaction_id"].duplicated().sum())

# 6. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())

# 7. Transaction type distribution
print("\n--- TRANSACTION TYPES ---")
print(df["transaction_type"].value_counts())

# 8. Flagged transaction distribution
print("\n--- FLAGGED TRANSACTIONS ---")
print(df["is_flagged"].value_counts())

# 9. Average transaction amount
print("\n--- AVERAGE TRANSACTION AMOUNT ---")
print(df["amount"].mean())

# 10. Save a summary report
summary = {
    "total_transactions": len(df),
    "unique_customers": df["customer_id"].nunique(),
    "unique_merchants": df["merchant_id"].nunique(),
    "average_amount": round(df["amount"].mean(), 2),
    "flagged_transactions": int(df["is_flagged"].sum())
}

print("\n--- DATASET SUMMARY ---")
for key, value in summary.items():
    print(f"{key}: {value}")
