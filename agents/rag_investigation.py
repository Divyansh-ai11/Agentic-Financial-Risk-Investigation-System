
import json
from pathlib import Path

from rag.retriever import retrieve_documents
from agents.root_cause_agent import investigate_root_cause

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "evidence_records.json"


def investigate_with_rag(record):

    query = record["triage_reasons"]

    # Retrieve similar historical cases
    similar_cases = retrieve_documents(query, top_k=3)

    # Analyze current case evidence
    analysis = investigate_root_cause(record)

    return {
        "case_id": record["case_id"],
        "similar_cases": [
            {
                "case_id": item["document"]["case_id"],
                "similarity": item["similarity"]
            }
            for item in similar_cases
        ],
        "root_cause_analysis": analysis
    }


if __name__ == "__main__":

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    result = investigate_with_rag(records[0])

    output_file = BASE_DIR / "reports" / "rag_result.json"

    output_file.parent.mkdir(exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("RAG investigation completed!")
    print("Similar cases retrieved:", len(result["similar_cases"]))
    print("Saved at:", output_file)
