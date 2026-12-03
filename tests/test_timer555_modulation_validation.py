import math

import pytest

from app.simulation.timing.timer555_modulation import calculate_pwm_pulse_width


@pytest.mark.parametrize(
    ("name", "value", "message"),
    [
        ("ra_ohm", 0.0, "ra_ohm must be finite and positive"),
        ("ra_ohm", math.nan, "ra_ohm must be finite and positive"),
        ("c_farad", -1.0, "c_farad must be finite and positive"),
        ("c_farad", math.inf, "c_farad must be finite and positive"),
        ("vcc", 0.0, "vcc must be finite and positive"),
        ("vcc", math.nan, "vcc must be finite and positive"),
        ("v_mod", -0.1, "v_mod must be finite and between 0 and vcc"),
        ("v_mod", 5.0, "v_mod must be finite and between 0 and vcc"),
        ("v_mod", math.inf, "v_mod must be finite and between 0 and vcc"),
    ],
)
def test_pwm_pulse_width_rejects_invalid_inputs(name, value, message):
    parameters = {"ra_ohm": 10_000.0, "c_farad": 1e-6, "vcc": 5.0, "v_mod": 2.0}
    parameters[name] = value

    with pytest.raises(ValueError, match=message):
        calculate_pwm_pulse_width(**parameters)


def test_pwm_pulse_width_preserves_valid_calculation():
    assert calculate_pwm_pulse_width(10_000.0, 1e-6, 5.0, 2.0) == pytest.approx(
        -0.01 * math.log(0.6)
    )


def test_pwm_pulse_width_rejects_overflowing_time_constant():
    with pytest.raises(ValueError, match="non-finite time constant"):
        calculate_pwm_pulse_width(1e308, 1e308, 5.0, 2.0)
