import pytest


@pytest.mark.parametrize("payload", [[], ["opamp"], "opamp", 7])
def test_lab_api_rejects_non_object_json_payloads(client, payload):
    response = client.post("/lab/simulate", json=payload)

    assert response.status_code == 400
    assert response.get_json() == {
        "ok": False,
        "error": "Expected a JSON object.",
    }
