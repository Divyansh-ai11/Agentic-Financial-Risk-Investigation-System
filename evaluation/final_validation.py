import os

required_files = [
    "data/investigation_dataset.csv",
    "data/evidence_records.json",
    "rag/documents.json",
    "rag/faiss.index",
    "rag/metadata.json",
    "reports/python_investigation_results.json",
    "reports/graphrag_result.json",
    "graph/create_graph.py",
    "agents/graphrag_investigation.py",
    "backend/main.py",
    "frontend/app.py",
    "tests/test_api.py"
]

missing = []

for file in required_files:
    if os.path.exists(file):
        print("FOUND:", file)
    else:
        print("MISSING:", file)
        missing.append(file)

print("\nValidation complete.")
print("Missing files:", len(missing))

if not missing:
    print("PROJECT FILE VALIDATION: PASSED")
else:
    print("PROJECT FILE VALIDATION: INCOMPLETE")