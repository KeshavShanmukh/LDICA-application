import math

import pytest

from app.simulation.timing.xr2206_generator import xr2206_output_frequency


@pytest.mark.parametrize(
    ("components", "message"),
    [
        ((0.0, 1e-9), "r_timing must be finite and positive"),
        ((math.nan, 1e-9), "r_timing must be finite and positive"),
        ((10_000.0, -1e-9), "c_timing must be finite and positive"),
        ((10_000.0, math.inf), "c_timing must be finite and positive"),
        ((1e308, 1e308), "Timing component product must be finite and positive"),
        ((1e-300, 1e-300), "Timing component product must be finite and positive"),
    ],
)
def test_xr2206_rejects_invalid_timing_components(components, message):
    with pytest.raises(ValueError, match=message):
        xr2206_output_frequency(*components)


def test_xr2206_calculates_frequency_for_valid_components():
    assert xr2206_output_frequency(10_000.0, 1e-9) == pytest.approx(100_000.0)
