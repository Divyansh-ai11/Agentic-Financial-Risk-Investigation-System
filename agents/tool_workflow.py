
import json
from pathlib import Path
from agents.langgraph_workflow import app
from tools.investigation_tools import (
    get_transaction,
    get_transaction_risk
)

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "evidence_records.json"


def run_case(record):

    # Retrieve transaction information
    transaction = get_transaction(record["transaction_id"])

    # Retrieve risk indicators
    risk = get_transaction_risk(record["transaction_id"])

    # Run existing LangGraph workflow
    result = app.invoke({
        "record": record,
        "verification": {},
        "root_cause": {},
        "status": "pending"
    })

    return {
        "case_id": record["case_id"],
        "transaction_data": transaction,
        "risk_data": risk,
        "investigation": result
    }


if __name__ == "__main__":

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    results = [run_case(record) for record in records]

    output_dir = BASE_DIR / "reports"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "tool_workflow_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4, default=str)

    print("Tool-integrated workflow completed!")
    print("Cases processed:", len(results))
    print("Saved at:", output_file)
