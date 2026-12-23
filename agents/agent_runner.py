
import json
from pathlib import Path

from agents.root_cause_agent import investigate_root_cause
from agents.evidence_verification_agent import verify_evidence

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "evidence_records.json"


def run_investigation(record):

    # Step 1: Verify evidence
    verification = verify_evidence(record)

    if not verification["valid"]:
        return {
            "case_id": record.get("case_id"),
            "status": "rejected",
            "errors": verification["errors"]
        }

    # Step 2: Investigate possible causes
    root_cause = investigate_root_cause(record)

    return {
        "case_id": record["case_id"],
        "status": "completed",
        "verification": verification,
        "root_cause_analysis": root_cause
    }


if __name__ == "__main__":

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    results = []

    for record in records:
        results.append(run_investigation(record))

    output_dir = BASE_DIR / "reports"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "python_investigation_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    completed = sum(
        result["status"] == "completed" for result in results
    )

    print("Investigation workflow completed!")
    print("Total cases:", len(results))
    print("Completed:", completed)
    print("Rejected:", len(results) - completed)
    print("Saved at:", output_file)
