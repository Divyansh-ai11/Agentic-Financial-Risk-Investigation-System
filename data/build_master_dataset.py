
import pandas as pd
from pathlib import Path

# --------------------------------
# 1. DEFINE FILE LOCATIONS
# --------------------------------

BASE_DIR = Path(__file__).resolve().parent

# --------------------------------
# 2. LOAD ALL DATASETS
# --------------------------------

transactions = pd.read_csv(
    BASE_DIR / "cleaned_transactions.csv"
)

customers = pd.read_csv(
    BASE_DIR / "customers.csv"
)

merchants = pd.read_csv(
    BASE_DIR / "merchants.csv"
)

devices = pd.read_csv(
    BASE_DIR / "devices.csv"
)

cases = pd.read_csv(
    BASE_DIR / "investigation_cases.csv"
)

print("All datasets loaded successfully!")

# --------------------------------
# 3. MERGE CUSTOMER INFORMATION
# --------------------------------

master = transactions.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# --------------------------------
# 4. MERGE MERCHANT INFORMATION
# --------------------------------

master = master.merge(
    merchants,
    on="merchant_id",
    how="left",
    validate="many_to_one"
)

# --------------------------------
# 5. MERGE DEVICE INFORMATION
# --------------------------------

master = master.merge(
    devices,
    on="device_id",
    how="left",
    validate="many_to_one"
)

# --------------------------------
# 6. MERGE INVESTIGATION CASES
# --------------------------------

master = master.merge(
    cases[
        [
            "transaction_id",
            "case_id",
            "case_status",
            "alert_reason"
        ]
    ],
    on="transaction_id",
    how="left",
    validate="one_to_one"
)

# --------------------------------
# 7. IDENTIFY UNMATCHED RECORDS
# --------------------------------

print("\n--- MISSING CUSTOMER PROFILES ---")
print(master["age"].isnull().sum())

print("\n--- MISSING MERCHANT PROFILES ---")
print(master["merchant_category"].isnull().sum())

print("\n--- MISSING DEVICE PROFILES ---")
print(master["device_type"].isnull().sum())

# --------------------------------
# 8. ADD INVESTIGATION STATUS
# --------------------------------

master["case_status"] = master[
    "case_status"
].fillna("not_flagged_for_review")

# --------------------------------
# 9. SAVE MASTER DATASET
# --------------------------------

OUTPUT_FILE = BASE_DIR / "master_transactions.csv"

master.to_csv(
    OUTPUT_FILE,
    index=False
)

# --------------------------------
# 10. DISPLAY RESULTS
# --------------------------------

print("\nMASTER DATASET CREATED SUCCESSFULLY!")

print("Total rows:", len(master))
print("Total columns:", len(master.columns))

print("\nColumns:")
print(master.columns.tolist())

print("\nFirst five records:")
print(master.head())

print("\nSaved at:", OUTPUT_FILE)
