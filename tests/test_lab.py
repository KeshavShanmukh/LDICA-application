"""Tests for virtual lab API input validation."""
from __future__ import annotations

import pytest


@pytest.mark.parametrize(
    ("payload", "expected_error"),
    [
        ({"mode": "adc", "bits": 2.5}, "Bits must be a whole number."),
        ({"mode": "logic", "a": 0.5}, "A must be a whole number."),
        ({"mode": "logic", "b": 0.5}, "B must be a whole number."),
    ],
)
def test_simulate_rejects_fractional_integer_inputs(client, payload, expected_error):
    response = client.post("/lab/simulate", json=payload)

    assert response.status_code == 400
    assert response.get_json() == {"ok": False, "error": expected_error}


def test_simulate_accepts_integral_decimal_inputs(client):
    response = client.post("/lab/simulate", json={"mode": "adc", "bits": "2.0"})

    assert response.status_code == 200
    assert response.get_json()["result"]["levels"] == 4
