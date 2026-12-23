import json
from graph.connection import driver
from rag.retriever import retrieve_documents


def get_graph_context(transaction_id):
    with driver.session() as session:
        result = session.run("""
            MATCH (c:Customer)-[:MADE]->(t:Transaction {
                transaction_id: $transaction_id
            })
            OPTIONAL MATCH (t)-[:PAID_TO]->(m:Merchant)
            OPTIONAL MATCH (t)-[:USED]->(d:Device)
            RETURN c.customer_id AS customer,
                   m.merchant_id AS merchant,
                   d.device_id AS device
        """, transaction_id=transaction_id)

        record = result.single()

        return dict(record) if record else {}


def investigate(transaction_id):
    graph_context = get_graph_context(transaction_id)

    documents = retrieve_documents(
        f"Transaction {transaction_id}",
        top_k=3
    )

    result = {
        "transaction_id": transaction_id,
        "graph_context": graph_context,
        "similar_evidence": documents
    }

    return result


if __name__ == "__main__":
    try:
        result = investigate("TXN0022")

        with open("reports/graphrag_result.json", "w") as file:
            json.dump(result, file, indent=4, default=str)

        print("GraphRAG investigation completed!")
        print(json.dumps(result, indent=2, default=str))

    finally:
        driver.close()