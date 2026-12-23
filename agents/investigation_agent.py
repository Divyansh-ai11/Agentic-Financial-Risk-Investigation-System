
import json
from google import genai

from config import GEMINI_API_KEY

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


def investigate_case(case_data):
    """
    Analyze one financial investigation case
    using the evidence provided.
    """

    # Convert case information into readable JSON
    case_json = json.dumps(case_data, indent=4)

    # Instructions given to the AI agent
    prompt = f"""
    You are a Financial Risk Investigation Agent.

    Your responsibility is to analyze financial transaction
    evidence and prepare an investigation report.

    Follow these rules:

    1. Use only the evidence provided.
    2. Do not assume that a flagged transaction is fraud.
    3. Clearly separate observed facts from possible explanations.
    4. Mention missing information and uncertainty.
    5. Recommend practical checks for a human investigator.
    6. Never claim that fraud is confirmed without proof.

    Use the following report structure:

    CASE SUMMARY:
    EVIDENCE ANALYSIS:
    POSSIBLE EXPLANATIONS:
    MISSING INFORMATION:
    RECOMMENDED CHECKS:
    INVESTIGATION CONCLUSION:

    Case evidence:

    {case_json}
    """

    # Send the prompt to Gemini
    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=prompt
    )

    return response.text


# Test the agent independently
if __name__ == "__main__":

    # Load one investigation evidence record
    with open(
        "data/evidence_records.json",
        "r",
        encoding="utf-8"
    ) as file:
        evidence_records = json.load(file)

    if not evidence_records:
        raise ValueError("No evidence records available.")

    # Select the first investigation case
    sample_case = evidence_records[0]

    print("Starting Financial Risk Investigation Agent...")
    print("Case ID:", sample_case["case_id"])

    # Investigate the case
    report = investigate_case(sample_case)

    print("\nINVESTIGATION REPORT")
    print("=" * 60)
    print(report)
