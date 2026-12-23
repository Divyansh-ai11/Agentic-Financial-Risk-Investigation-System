
import pandas as pd
import json
from pathlib import Path

# Locate the data folder
BASE_DIR = Path(__file__).resolve().parent

# Input and output files
INPUT_FILE = BASE_DIR / "investigation_dataset.csv"
OUTPUT_FILE = BASE_DIR / "evidence_records.json"

# Load investigation dataset
df = pd.read_csv(INPUT_FILE)

evidence_records = []

# Generate evidence for every investigation case
for _, row in df.iterrows():

    evidence = []

    if row["high_value_transaction"] == 1:
        evidence.append({
            "type": "high_transaction_amount",
            "description": "Transaction amount is in the highest 5% of this dataset.",
            "observed_value": float(row["amount"])
        })

    if row["new_device_after_history"] == 1:
        evidence.append({
            "type": "new_device",
            "description": "This device was not observed in the customer's earlier transactions.",
            "observed_value": str(row["device_id"])
        })

    if row["new_location_after_history"] == 1:
        evidence.append({
            "type": "new_location",
            "description": "This location was not observed in the customer's earlier transactions.",
            "observed_value": str(row["location"])
        })

    if row["late_night_transaction"] == 1:
        evidence.append({
            "type": "late_night_activity",
            "description": "Transaction occurred between midnight and 5 AM.",
            "observed_value": int(row["transaction_hour"])
        })

    if (
        row["has_customer_history"] == 1
        and row["amount_vs_customer_avg"] >= 3
    ):
        evidence.append({
            "type": "unusual_amount_for_customer",
            "description": "Transaction amount is at least three times the customer's previous average.",
            "observed_value": round(
                float(row["amount_vs_customer_avg"]), 2
            )
        })

    # Create one structured record per case
    record = {
        "case_id": str(row["case_id"]),
        "transaction_id": str(row["transaction_id"]),
        "customer_id": str(row["customer_id"]),
        "triage_score": int(row["triage_score"]),
        "triage_reasons": str(row["triage_reasons"]),
        "evidence_count": len(evidence),
        "evidence": evidence
    }

    evidence_records.append(record)

# Save records as JSON
with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(evidence_records, file, indent=4)

print("Evidence records generated successfully!")
print("Total cases:", len(evidence_records))
print("Saved at:", OUTPUT_FILE)

# Display one example
if evidence_records:
    print("\nExample evidence record:")
    print(json.dumps(evidence_records[0], indent=4))
