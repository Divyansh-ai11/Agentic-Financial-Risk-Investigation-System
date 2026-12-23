
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Make generated data reproducible
random.seed(42)

# Project directory
BASE_DIR = Path(__file__).resolve().parent

# Output CSV file
OUTPUT_FILE = BASE_DIR / "transactions.csv"

# Sample values
customers = [f"CUST{i}" for i in range(101, 111)]
merchants = [f"MERCH{i}" for i in range(201, 206)]
devices = [f"DEV{i}" for i in range(501, 511)]

locations = [
    "Mumbai",
    "Delhi",
    "Bangalore",
    "Hyderabad",
    "Pune"
]

transaction_types = [
    "payment",
    "transfer",
    "refund"
]

# Generate transaction records
transactions = []

start_time = datetime(2026, 12, 1, 9, 0, 0)

for i in range(1, 101):

    customer = random.choice(customers)

    transaction = {
        "transaction_id": f"TXN{i:04d}",
        "customer_id": customer,
        "merchant_id": random.choice(merchants),
        "amount": round(random.uniform(100, 100000), 2),
        "transaction_type": random.choice(transaction_types),
        "location": random.choice(locations),
        "device_id": random.choice(devices),
        "ip_address": f"192.168.1.{random.randint(1, 254)}",
        "timestamp": (
            start_time + timedelta(minutes=i * 15)
        ).isoformat(),
        "is_flagged": random.choice([0, 0, 0, 0, 1])
    }

    transactions.append(transaction)

# Save records into CSV
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=transactions[0].keys()
    )

    writer.writeheader()
    writer.writerows(transactions)

print("Dataset generated successfully!")
print(f"Total transactions: {len(transactions)}")
print(f"Saved at: {OUTPUT_FILE}")
