import pandas as pd
from graph.connection import driver

df = pd.read_csv("data/investigation_dataset.csv")

def create_graph():
    with driver.session() as session:
        for _, row in df.iterrows():
            session.run("""
                MERGE (c:Customer {customer_id: $customer_id})
                MERGE (m:Merchant {merchant_id: $merchant_id})
                MERGE (d:Device {device_id: $device_id})
                MERGE (t:Transaction {transaction_id: $transaction_id})

                MERGE (c)-[:MADE]->(t)
                MERGE (t)-[:PAID_TO]->(m)
                MERGE (t)-[:USED]->(d)
            """,
                customer_id=str(row["customer_id"]),
                merchant_id=str(row["merchant_id"]),
                device_id=str(row["device_id"]),
                transaction_id=str(row["transaction_id"])
            )

    print("Graph created successfully!")

if __name__ == "__main__":
    try:
        create_graph()
    finally:
        driver.close()