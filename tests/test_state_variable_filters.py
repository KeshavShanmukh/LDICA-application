import math

import pytest

from app.simulation.analog.filters_state_variable import khn_filter_parameters


def test_khn_filter_parameters_returns_frequency_and_quality_factor():
    frequency, quality_factor = khn_filter_parameters(10_000.0, 10e-9, 20_000.0, 10_000.0)

    assert math.isclose(frequency, 1 / (2 * math.pi * 10_000.0 * 10e-9))
    assert quality_factor == 0.75


@pytest.mark.parametrize("invalid_value", [0.0, -1.0, math.nan, math.inf, True])
@pytest.mark.parametrize("argument_index", range(4))
def test_khn_filter_parameters_rejects_nonpositive_or_nonfinite_components(
    invalid_value, argument_index
):
    values = [10_000.0, 10e-9, 20_000.0, 10_000.0]
    values[argument_index] = invalid_value

    with pytest.raises(ValueError, match="finite and positive"):
        khn_filter_parameters(*values)
