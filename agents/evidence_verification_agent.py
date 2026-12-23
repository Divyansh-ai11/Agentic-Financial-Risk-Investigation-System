import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "evidence_records.json"


def verify_evidence(record):
    errors = []

    required = [
        "case_id",
        "transaction_id",
        "customer_id",
        "evidence",
        "evidence_count"
    ]

    for field in required:
        if field not in record:
            errors.append(f"Missing field: {field}")

    if errors:
        return {"valid": False, "errors": errors}

    if record["evidence_count"] != len(record["evidence"]):
        errors.append("Evidence count mismatch")

    for index, item in enumerate(record["evidence"]):
        for field in ["type", "description", "observed_value"]:
            if field not in item:
                errors.append(
                    f"Evidence item {index}: missing {field}"
                )

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }


if __name__ == "__main__":
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        records = json.load(file)

    valid_count = 0

    for record in records:
        result = verify_evidence(record)

        if result["valid"]:
            valid_count += 1
        else:
            print(record.get("case_id"), result["errors"])

    print("Total cases:", len(records))
    print("Valid cases:", valid_count)
    print("Invalid cases:", len(records) - valid_count)