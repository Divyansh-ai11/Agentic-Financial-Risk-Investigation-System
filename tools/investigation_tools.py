
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "investigation_dataset.csv"


def load_data():
    return pd.read_csv(DATA_FILE)


def get_transaction(transaction_id):
    df = load_data()
    result = df[df["transaction_id"] == transaction_id]

    if result.empty:
        return {"error": "Transaction not found"}

    return result.iloc[0].to_dict()


def get_customer_transactions(customer_id):
    df = load_data()
    result = df[df["customer_id"] == customer_id]

    if result.empty:
        return {"error": "Customer not found"}

    return result.to_dict(orient="records")


def get_merchant_transactions(merchant_id):
    df = load_data()
    result = df[df["merchant_id"] == merchant_id]

    if result.empty:
        return {"error": "Merchant not found"}

    return result.to_dict(orient="records")

def get_transaction_risk(transaction_id):
    df = load_data()
    result = df[df["transaction_id"] == transaction_id]

    if result.empty:
        return {"error": "Transaction not found"}

    row = result.iloc[0]

    return {
        "transaction_id": transaction_id,
        "triage_score": int(row["triage_score"]),
        "triage_reasons": row["triage_reasons"],
        "high_value": int(row["high_value_transaction"]),
        "late_night": int(row["late_night_transaction"]),
        "new_device": int(row["new_device_after_history"]),
        "new_location": int(row["new_location_after_history"])
    }
