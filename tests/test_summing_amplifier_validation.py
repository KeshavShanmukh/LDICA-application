import math

import pytest

from app.simulation.analog.linear_stages import summing_amplifier_output


@pytest.mark.parametrize("resistance", [0.0, -1.0, math.nan, math.inf])
def test_summing_amplifier_rejects_invalid_feedback_resistance(resistance):
    with pytest.raises(ValueError, match="r_feedback must be finite and positive"):
        summing_amplifier_output([(1.0, 1000.0)], resistance)


@pytest.mark.parametrize("resistance", [0.0, -1.0, math.nan, math.inf])
def test_summing_amplifier_rejects_invalid_input_resistance(resistance):
    with pytest.raises(ValueError, match="input resistances must be finite and positive"):
        summing_amplifier_output([(1.0, resistance)], 1000.0)


def test_summing_amplifier_preserves_valid_resistor_calculation():
    assert summing_amplifier_output([(1.0, 1000.0), (2.0, 2000.0)], 1000.0) == -2.0
