
def investigate_root_cause(record):

    possible_causes = []

    for item in record.get("evidence", []):

        evidence_type = item.get("type")

        if evidence_type == "new_device":
            possible_causes.append(
                "Transaction may have originated from an unfamiliar device."
            )

        elif evidence_type == "new_location":
            possible_causes.append(
                "Transaction may have originated from an unfamiliar location."
            )

        elif evidence_type == "high_transaction_amount":
            possible_causes.append(
                "Transaction amount is unusually high compared with this dataset."
            )

        elif evidence_type == "late_night_activity":
            possible_causes.append(
                "Transaction occurred during late-night hours."
            )

        elif evidence_type == "unusual_amount_for_customer":
            possible_causes.append(
                "Transaction amount is substantially higher than the customer's previous average."
            )

    if not possible_causes:
        possible_causes.append(
            "No configured root-cause indicators were identified."
        )

    return {
        "case_id": record.get("case_id"),
        "possible_causes": possible_causes,
        "conclusion": "Possible explanations only; further investigation is required."
    }
