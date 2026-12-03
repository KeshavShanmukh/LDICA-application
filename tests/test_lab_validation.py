import pytest


@pytest.mark.parametrize(
    "payload",
    [
        {"mode": "adc", "bits": 8.5},
        {"mode": "logic", "a": 0.5},
        {"mode": "logic", "b": 0.5},
    ],
)
def test_lab_api_rejects_fractional_discrete_inputs(client, payload):
    response = client.post("/lab/simulate", json=payload)

    assert response.status_code == 400
    assert "whole number" in response.get_json()["error"]
