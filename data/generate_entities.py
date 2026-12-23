
import pandas as pd
import random
from pathlib import Path

random.seed(42)

BASE_DIR = Path(__file__).resolve().parent

# Load existing transactions
transactions = pd.read_csv(
    BASE_DIR / "transactions.csv"
)

# ----------------------------------
# 1. CUSTOMER DATASET
# ----------------------------------

customer_ids = sorted(
    transactions["customer_id"].unique()
)

customers = []

for customer_id in customer_ids:

    customers.append({
        "customer_id": customer_id,
        "age": random.randint(20, 65),
        "account_type": random.choice([
            "savings",
            "current",
            "digital"
        ]),
        "account_age_months": random.randint(3, 120),
        "home_location": random.choice([
            "Mumbai",
            "Delhi",
            "Bangalore",
            "Hyderabad",
            "Pune"
        ])
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    BASE_DIR / "customers.csv",
    index=False
)

# ----------------------------------
# 2. MERCHANT DATASET
# ----------------------------------

merchant_ids = sorted(
    transactions["merchant_id"].unique()
)

merchants = []

for merchant_id in merchant_ids:

    merchants.append({
        "merchant_id": merchant_id,
        "merchant_category": random.choice([
            "Retail",
            "Electronics",
            "Travel",
            "Food",
            "Entertainment"
        ]),
        "merchant_location": random.choice([
            "Mumbai",
            "Delhi",
            "Bangalore",
            "Hyderabad",
            "Pune"
        ]),
        "merchant_age_months": random.randint(6, 100)
    })

merchants_df = pd.DataFrame(merchants)

merchants_df.to_csv(
    BASE_DIR / "merchants.csv",
    index=False
)

# ----------------------------------
# 3. DEVICE DATASET
# ----------------------------------

device_ids = sorted(
    transactions["device_id"].unique()
)

devices = []

for device_id in device_ids:

    devices.append({
        "device_id": device_id,
        "device_type": random.choice([
            "Mobile",
            "Desktop",
            "Tablet"
        ]),
        "operating_system": random.choice([
            "Android",
            "Windows",
            "iOS",
            "Linux"
        ])
    })

devices_df = pd.DataFrame(devices)

devices_df.to_csv(
    BASE_DIR / "devices.csv",
    index=False
)

# ----------------------------------
# 4. INVESTIGATION CASE DATASET
# ----------------------------------

# Create cases from transactions marked for review.
# These flags are synthetic and do not represent
# verified fraudulent transactions.

flagged_transactions = transactions[
    transactions["is_flagged"] == 1
]

cases = []

for _, row in flagged_transactions.iterrows():

    cases.append({
        "case_id": f"CASE_{row['transaction_id']}",
        "transaction_id": row["transaction_id"],
        "customer_id": row["customer_id"],
        "case_status": "pending",
        "alert_reason": "synthetic_review_flag",
        "investigation_result": "not_investigated"
    })

cases_df = pd.DataFrame(cases)

cases_df.to_csv(
    BASE_DIR / "investigation_cases.csv",
    index=False
)

# ----------------------------------
# 5. DISPLAY RESULTS
# ----------------------------------

print("\nENTITY DATASETS CREATED SUCCESSFULLY")

print("\nCustomers:", len(customers_df))
print("Merchants:", len(merchants_df))
print("Devices:", len(devices_df))
print("Investigation Cases:", len(cases_df))

print("\nGenerated files:")

for filename in [
    "customers.csv",
    "merchants.csv",
    "devices.csv",
    "investigation_cases.csv"
]:
    print(filename)
