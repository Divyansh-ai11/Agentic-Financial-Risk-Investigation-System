from agents.root_cause_agent import investigate_root_cause
from agents.evidence_verification_agent import verify_evidence


def test_root_cause_agent():
    record = {
        "case_id": "CASE001",
        "evidence": [
            {"type": "new_device"}
        ]
    }

    result = investigate_root_cause(record)

    assert "possible_causes" in result
    assert len(result["possible_causes"]) > 0


def test_evidence_verification_valid():
    record = {
        "case_id": "CASE001",
        "transaction_id": "TXN001",
        "customer_id": "CUST001",
        "evidence_count": 1,
        "evidence": [
            {
                "type": "new_device",
                "description": "Unfamiliar device",
                "observed_value": "DEV009"
            }
        ]
    }

    result = verify_evidence(record)

    assert result["valid"] is True


def test_evidence_verification_invalid():
    result = verify_evidence({})

    assert result["valid"] is False