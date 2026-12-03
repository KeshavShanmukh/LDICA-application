import math

import pytest

from app.simulation.analog.filters_butterworth import butterworth_transfer_magnitude


@pytest.mark.parametrize("order", [0, -1, 1.5, True])
def test_butterworth_transfer_rejects_invalid_order(order):
    with pytest.raises(ValueError, match="positive integer"):
        butterworth_transfer_magnitude(order, 1000.0, 500.0)


@pytest.mark.parametrize("cutoff", [0.0, -1000.0, math.inf, math.nan])
def test_butterworth_transfer_rejects_invalid_cutoff(cutoff):
    with pytest.raises(ValueError, match="Cutoff frequency"):
        butterworth_transfer_magnitude(2, cutoff, 500.0)


@pytest.mark.parametrize("frequency", [-1.0, math.inf, math.nan])
def test_butterworth_transfer_rejects_invalid_frequency(frequency):
    with pytest.raises(ValueError, match="Frequency"):
        butterworth_transfer_magnitude(2, 1000.0, frequency)


def test_butterworth_transfer_keeps_valid_response():
    assert butterworth_transfer_magnitude(2, 1000.0, 0.0) == 1.0
    assert math.isclose(
        butterworth_transfer_magnitude(2, 1000.0, 1000.0),
        1 / math.sqrt(2),
    )
