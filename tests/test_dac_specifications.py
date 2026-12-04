import math

import pytest

from app.simulation.converters.dac_specifications import calculate_dac_dnl_inl


def test_calculate_dac_dnl_inl_for_valid_sweep():
    dnl, inl, is_monotonic = calculate_dac_dnl_inl([0.0, 1.0, 2.1], 2.0)

    assert dnl == [0.0, 0.0, pytest.approx(0.1)]
    assert inl == [0.0, 0.0, pytest.approx(0.1)]
    assert is_monotonic is True


@pytest.mark.parametrize("actual_voltages", [[], [0.0]])
def test_calculate_dac_dnl_inl_requires_at_least_two_codes(actual_voltages):
    with pytest.raises(ValueError, match="at least two codes"):
        calculate_dac_dnl_inl(actual_voltages, 1.0)


@pytest.mark.parametrize("v_fs", [0.0, -1.0, math.inf, -math.inf, math.nan])
def test_calculate_dac_dnl_inl_requires_positive_finite_full_scale(v_fs):
    with pytest.raises(ValueError, match="positive finite"):
        calculate_dac_dnl_inl([0.0, 1.0], v_fs)


@pytest.mark.parametrize("bad_voltage", [math.inf, -math.inf, math.nan])
def test_calculate_dac_dnl_inl_rejects_non_finite_samples(bad_voltage):
    with pytest.raises(ValueError, match="finite values"):
        calculate_dac_dnl_inl([0.0, bad_voltage], 1.0)
