
import json
from pathlib import Path
from typing import TypedDict

from langgraph.graph import StateGraph, END

from agents.evidence_verification_agent import verify_evidence
from agents.root_cause_agent import investigate_root_cause


# Define workflow state
class InvestigationState(TypedDict):
    record: dict
    verification: dict
    root_cause: dict
    status: str


# Node 1: Verify evidence
def verification_node(state: InvestigationState):
    result = verify_evidence(state["record"])

    return {
        "verification": result,
        "status": "verified" if result["valid"] else "rejected"
    }


# Node 2: Analyze possible causes
def root_cause_node(state: InvestigationState):
    result = investigate_root_cause(state["record"])

    return {
        "root_cause": result,
        "status": "completed"
    }


# Decide next step
def route_after_verification(state: InvestigationState):
    if state["status"] == "verified":
        return "analyze"

    return END


# Build LangGraph
workflow = StateGraph(InvestigationState)

workflow.add_node("verify", verification_node)
workflow.add_node("analyze", root_cause_node)

workflow.set_entry_point("verify")

workflow.add_conditional_edges(
    "verify",
    route_after_verification,
    {
        "analyze": "analyze",
        END: END
    }
)

workflow.add_edge("analyze", END)

# Compile workflow
app = workflow.compile()


# Run workflow
if __name__ == "__main__":

    base_dir = Path(__file__).resolve().parent.parent
    input_file = base_dir / "data" / "evidence_records.json"

    with open(input_file, "r", encoding="utf-8") as file:
        records = json.load(file)

    results = []

    for record in records:
        initial_state = {
            "record": record,
            "verification": {},
            "root_cause": {},
            "status": "pending"
        }

        result = app.invoke(initial_state)

        results.append({
            "case_id": record["case_id"],
            "status": result["status"],
            "verification": result["verification"],
            "root_cause": result.get("root_cause", {})
        })

    output_dir = base_dir / "reports"
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "langgraph_results.json"

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print("LangGraph workflow completed!")
    print("Total cases:", len(results))
    print("Completed:", sum(r["status"] == "completed" for r in results))
    print("Rejected:", sum(r["status"] == "rejected" for r in results))
    print("Saved at:", output_file)
