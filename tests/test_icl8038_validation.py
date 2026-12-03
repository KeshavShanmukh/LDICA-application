import math

import pytest

from app.simulation.timing.icl8038_generator import icl8038_frequency


@pytest.mark.parametrize(
    ("components", "message"),
    [
        ((math.nan, 10_000.0, 1e-9), "Components must be finite and positive"),
        ((10_000.0, math.inf, 1e-9), "Components must be finite and positive"),
        ((10_000.0, 10_000.0, -1e-9), "Components must be finite and positive"),
        ((1e308, 10_000.0, 1e308), "invalid timing product"),
        ((1e-300, 10_000.0, 1e-300), "invalid timing product"),
    ],
)
def test_icl8038_rejects_invalid_timing_components(components, message):
    with pytest.raises(ValueError, match=message):
        icl8038_frequency(*components)


def test_icl8038_calculates_frequency_for_valid_components():
    assert icl8038_frequency(10_000.0, 10_000.0, 1e-9) == pytest.approx(33_000.0)
