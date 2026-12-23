
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "evidence_records.json"
OUTPUT_FILE = BASE_DIR / "rag" / "documents.json"


def build_documents():

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    documents = []

    for record in records:

        evidence_text = " ".join(
            item["description"] + " " + str(item["observed_value"])
            for item in record["evidence"]
        )

        document = {
            "case_id": record["case_id"],
            "transaction_id": record["transaction_id"],
            "text": (
                f"Case ID: {record['case_id']}. "
                f"Transaction ID: {record['transaction_id']}. "
                f"Customer ID: {record['customer_id']}. "
                f"Risk score: {record['triage_score']}. "
                f"Risk reasons: {record['triage_reasons']}. "
                f"Evidence: {evidence_text}"
            )
        }

        documents.append(document)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)

    print("RAG documents created:", len(documents))
    print("Saved at:", OUTPUT_FILE)


if __name__ == "__main__":
    build_documents()
