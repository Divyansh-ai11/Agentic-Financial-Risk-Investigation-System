
import pandas as pd
from pathlib import Path

# Locate project data directory
BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "transactions.csv"
OUTPUT_FILE = BASE_DIR / "cleaned_transactions.csv"

# Load dataset
df = pd.read_csv(INPUT_FILE)

print("Original dataset:", df.shape)

# 1. Remove duplicate transaction IDs
df = df.drop_duplicates(subset=["transaction_id"])

# 2. Remove records with missing essential fields
required_columns = [
    "transaction_id",
    "customer_id",
    "merchant_id",
    "amount",
    "timestamp"
]

df = df.dropna(subset=required_columns)

# 3. Convert amount into numeric format
df["amount"] = pd.to_numeric(
    df["amount"],
    errors="coerce"
)

# 4. Remove invalid amounts
df = df.dropna(subset=["amount"])
df = df[df["amount"] > 0]

# 5. Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    errors="coerce"
)

df = df.dropna(subset=["timestamp"])

# 6. Create high-value transaction feature
amount_threshold = df["amount"].quantile(0.95)

df["high_value_transaction"] = (
    df["amount"] > amount_threshold
).astype(int)

# 7. Extract transaction hour
df["transaction_hour"] = df["timestamp"].dt.hour

# 8. Identify late-night transactions
df["late_night_transaction"] = (
    (df["transaction_hour"] >= 0) &
    (df["transaction_hour"] < 5)
).astype(int)

# 9. Count transactions per customer
customer_counts = df.groupby(
    "customer_id"
)["transaction_id"].transform("count")

df["customer_transaction_count"] = customer_counts

# 10. Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nData cleaning completed!")
print("Cleaned dataset:", df.shape)
print("High-value threshold:", round(amount_threshold, 2))
print("Output saved at:", OUTPUT_FILE)

print("\nNew features:")
print(
    df[
        [
            "high_value_transaction",
            "transaction_hour",
            "late_night_transaction",
            "customer_transaction_count"
        ]
    ].head()
)
