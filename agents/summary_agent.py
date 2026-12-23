
def generate_summary(result):

    if result["status"] == "rejected":
        return {
            "case_id": result["case_id"],
            "summary": "Case rejected because evidence validation failed."
        }

    causes = result["root_cause"]["possible_causes"]

    return {
        "case_id": result["case_id"],
        "summary": (
            f"Investigation completed. "
            f"{len(causes)} possible explanation(s) identified."
        ),
        "possible_causes": causes,
        "conclusion": "Human review is required."
    }
