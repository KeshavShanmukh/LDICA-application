import math

import pytest

from app.simulation.timing.pll_frequency_synthesis import pll_frequency_multiplier


@pytest.mark.parametrize("reference", [0.0, -1.0, math.nan, math.inf])
def test_frequency_multiplier_rejects_invalid_reference(reference):
    with pytest.raises(ValueError, match="f_ref must be finite and positive"):
        pll_frequency_multiplier(reference, 4)


def test_frequency_multiplier_rejects_overflowing_output():
    with pytest.raises(ValueError, match="Synthesized frequency must be finite"):
        pll_frequency_multiplier(1e308, 2)


def test_frequency_multiplier_preserves_valid_calculation():
    assert pll_frequency_multiplier(1_000_000.0, 4) == 4_000_000.0
