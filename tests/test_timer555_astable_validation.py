import math

import pytest

from app.simulation.timing.timer555_astable import astable_timing_parameters


@pytest.mark.parametrize("value", [math.nan, math.inf, -math.inf])
@pytest.mark.parametrize("component", ["ra_ohm", "rb_ohm", "c_farad"])
def test_astable_timing_rejects_non_finite_components(component, value):
    values = {"ra_ohm": 10_000.0, "rb_ohm": 10_000.0, "c_farad": 10e-9}
    values[component] = value

    with pytest.raises(ValueError, match="Components must be finite and positive"):
        astable_timing_parameters(**values)


def test_astable_timing_preserves_finite_component_calculation():
    result = astable_timing_parameters(10_000.0, 10_000.0, 10e-9)

    assert result["frequency_hz"] == pytest.approx(4800.0)
    assert result["duty_cycle"] == pytest.approx(2 / 3)
