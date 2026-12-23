
import json
from pathlib import Path

from agents.summary_agent import generate_summary

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "reports" / "langgraph_results.json"
OUTPUT_FILE = BASE_DIR / "reports" / "case_summaries.json"

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    results = json.load(file)

summaries = [generate_summary(result) for result in results]

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    json.dump(summaries, file, indent=4)

print("Case summaries generated!")
print("Total summaries:", len(summaries))
print("Saved at:", OUTPUT_FILE)
