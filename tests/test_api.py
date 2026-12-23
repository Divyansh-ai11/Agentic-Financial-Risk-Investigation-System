import requests

BASE_URL = "http://127.0.0.1:8000"


def test_api_health():
    response = requests.get(BASE_URL + "/", timeout=10)
    assert response.status_code == 200


def test_investigation_endpoint():
    response = requests.get(
        BASE_URL + "/investigate/TXN0022",
        timeout=60
    )

    assert response.status_code == 200

    data = response.json()

    assert "graph_context" in data
    assert "similar_evidence" in data
    assert isinstance(data["graph_context"], dict)
    assert isinstance(data["similar_evidence"], list)