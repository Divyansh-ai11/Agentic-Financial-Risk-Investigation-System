
import pandas as pd
from pathlib import Path

# ----------------------------------
# 1. LOAD MASTER DATASET
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "master_transactions.csv"
OUTPUT_FILE = BASE_DIR / "risk_features.csv"

df = pd.read_csv(INPUT_FILE)

# Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort transactions chronologically
df = df.sort_values(
    ["customer_id", "timestamp"]
).reset_index(drop=True)

print("Master dataset loaded:", df.shape)

# ----------------------------------
# 2. CUSTOMER TRANSACTION HISTORY
# ----------------------------------

# Number of previous transactions
df["customer_prior_transaction_count"] = (
    df.groupby("customer_id").cumcount()
)

# Previous average transaction amount
df["customer_previous_avg_amount"] = (
    df.groupby("customer_id")["amount"]
    .transform(
        lambda x: x.shift(1).expanding().mean()
    )
)

# Compare current amount with previous average
df["amount_vs_customer_avg"] = (
    df["amount"] /
    df["customer_previous_avg_amount"]
)

# ----------------------------------
# 3. NEW DEVICE DETECTION
# ----------------------------------

# Count previous uses of the same device
df["previous_device_uses"] = (
    df.groupby(["customer_id", "device_id"])
    .cumcount()
)

df["new_device_for_customer"] = (
    df["previous_device_uses"] == 0
).astype(int)

# ----------------------------------
# 4. NEW LOCATION DETECTION
# ----------------------------------

df["previous_location_uses"] = (
    df.groupby(["customer_id", "location"])
    .cumcount()
)

df["new_location_for_customer"] = (
    df["previous_location_uses"] == 0
).astype(int)

# ----------------------------------
# 5. TRANSACTION TIMING
# ----------------------------------

df["transaction_hour"] = df["timestamp"].dt.hour

df["late_night_transaction"] = (
    (df["transaction_hour"] >= 0) &
    (df["transaction_hour"] < 5)
).astype(int)

# ----------------------------------
# 6. MERCHANT ACTIVITY
# ----------------------------------

# Number of unique customers associated
# with each merchant in this dataset.
# This is a descriptive dataset-level feature.

df["merchant_unique_customer_count"] = (
    df.groupby("merchant_id")["customer_id"]
    .transform("nunique")
)

# ----------------------------------
# 7. HIGH-VALUE TRANSACTION
# ----------------------------------

threshold = df["amount"].quantile(0.95)

df["high_value_transaction"] = (
    df["amount"] > threshold
).astype(int)

# ----------------------------------
# 8. HANDLE FIRST TRANSACTION
# ----------------------------------

# A first transaction has no historical
# customer average for comparison.

df["has_customer_history"] = (
    df["customer_prior_transaction_count"] > 0
).astype(int)

# ----------------------------------
# 9. SAVE FINAL DATASET
# ----------------------------------

df.to_csv(OUTPUT_FILE, index=False)

print("\nRISK FEATURES CREATED SUCCESSFULLY!")

print("\nNew features:")

features = [
    "customer_prior_transaction_count",
    "customer_previous_avg_amount",
    "amount_vs_customer_avg",
    "new_device_for_customer",
    "new_location_for_customer",
    "merchant_unique_customer_count",
    "high_value_transaction",
    "late_night_transaction"
]

print(df[features].head(10))

print("\nFinal dataset shape:", df.shape)

print("\nSaved at:", OUTPUT_FILE)
