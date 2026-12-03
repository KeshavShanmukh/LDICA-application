import math

import pytest

from app.simulation.timing.pll565_loop_filter import pll_capture_range


@pytest.mark.parametrize("capacitance", [0.0, -1.0, math.nan, math.inf])
def test_pll_capture_range_rejects_invalid_capacitance(capacitance):
    with pytest.raises(ValueError, match="c2_farad must be finite and positive"):
        pll_capture_range(1000.0, capacitance)


@pytest.mark.parametrize("lock_range", [-1.0, math.nan, math.inf])
def test_pll_capture_range_rejects_invalid_lock_range(lock_range):
    with pytest.raises(ValueError, match="f_lock must be finite and non-negative"):
        pll_capture_range(lock_range, 1e-6)


def test_pll_capture_range_calculates_valid_values():
    expected = math.sqrt(1000.0 / (2.0 * math.pi * 3600.0 * 1e-6))

    assert pll_capture_range(1000.0, 1e-6) == pytest.approx(expected)
