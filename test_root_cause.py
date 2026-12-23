import json
from agents.root_cause_agent import investigate_root_cause

with open("data/evidence_records.json", "r", encoding="utf-8") as file:
    records = json.load(file)

result = investigate_root_cause(records[0])

print(json.dumps(result, indent=4))