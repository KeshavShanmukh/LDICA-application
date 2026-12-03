import math

import pytest

from app.simulation.timing.vco566 import (
    vco566_conversion_gain,
    vco566_output_frequency,
)


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("vcc", 0.0),
        ("vcc", math.nan),
        ("r1", -1.0),
        ("r1", math.inf),
        ("c1", 0.0),
        ("c1", -math.inf),
    ],
)
def test_vco_rejects_invalid_circuit_parameters(name, value):
    parameters = {"vcc": 12.0, "vc": 6.0, "r1": 10_000.0, "c1": 1e-9}
    parameters[name] = value

    with pytest.raises(ValueError, match="vcc, r1, and c1 must be finite and positive"):
        vco566_output_frequency(**parameters)


@pytest.mark.parametrize("vc", [-0.1, 12.1, math.nan, math.inf])
def test_vco_rejects_control_voltage_outside_supply(vc):
    with pytest.raises(ValueError, match="vc must be finite and between 0 and vcc"):
        vco566_output_frequency(12.0, vc, 10_000.0, 1e-9)


def test_vco_conversion_gain_validates_circuit_parameters():
    with pytest.raises(ValueError, match="vcc, r1, and c1 must be finite and positive"):
        vco566_conversion_gain(12.0, 0.0, 1e-9)


def test_vco_returns_positive_frequency_for_valid_control_voltage():
    assert vco566_output_frequency(12.0, 6.0, 10_000.0, 1e-9) == pytest.approx(
        100_000.0
    )
    assert vco566_conversion_gain(12.0, 10_000.0, 1e-9) > 0
