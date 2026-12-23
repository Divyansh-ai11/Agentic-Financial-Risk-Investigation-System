
import json
from pathlib import Path

# Locate the evidence file
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "evidence_records.json"

# Load JSON data
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    records = json.load(file)

print("Starting evidence validation...\n")

# Check 1: File contains records
assert isinstance(records, list), "Evidence data must be a list"
assert len(records) > 0, "No investigation records found"

# Check 2: Required case-level fields
required_case_fields = [
    "case_id",
    "transaction_id",
    "customer_id",
    "triage_score",
    "triage_reasons",
    "evidence_count",
    "evidence"
]

for index, record in enumerate(records):
    for field in required_case_fields:
        assert field in record, (
            f"Missing field '{field}' in record {index}"
        )

# Check 3: Case IDs must be unique
case_ids = [record["case_id"] for record in records]

assert len(case_ids) == len(set(case_ids)), (
    "Duplicate case IDs found"
)

# Check 4: Validate individual evidence items
for record in records:

    assert isinstance(record["evidence"], list), (
        f"Evidence must be a list for case {record['case_id']}"
    )

    assert record["evidence_count"] == len(record["evidence"]), (
        f"Evidence count mismatch for case {record['case_id']}"
    )

    for item in record["evidence"]:

        required_evidence_fields = [
            "type",
            "description",
            "observed_value"
        ]

        for field in required_evidence_fields:
            assert field in item, (
                f"Missing evidence field '{field}' "
                f"in case {record['case_id']}"
            )

# All checks passed
print("All validation checks passed!")
print("Total investigation cases:", len(records))
print("Total evidence items:", sum(
    record["evidence_count"] for record in records
))
print("Unique case IDs:", len(set(case_ids)))
