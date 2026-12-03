import math

import pytest

from app.simulation.analog.filters_butterworth import (
    butterworth_sallen_key_lowpass,
    butterworth_transfer_magnitude,
)


@pytest.mark.parametrize("fc_hz", [0.0, -1.0, math.nan, math.inf])
def test_sallen_key_rejects_invalid_cutoff(fc_hz):
    with pytest.raises(ValueError, match="fc_hz must be finite and positive"):
        butterworth_sallen_key_lowpass(fc_hz, 1000.0)


@pytest.mark.parametrize("r_val", [0.0, -1.0, math.nan, math.inf])
def test_sallen_key_rejects_invalid_resistance(r_val):
    with pytest.raises(ValueError, match="r_val must be finite and positive"):
        butterworth_sallen_key_lowpass(1000.0, r_val)


@pytest.mark.parametrize("order", [0, -1, 1.5, True])
def test_transfer_magnitude_rejects_invalid_order(order):
    with pytest.raises(ValueError, match="order must be a positive integer"):
        butterworth_transfer_magnitude(order, 1000.0, 1000.0)


@pytest.mark.parametrize("fc_hz", [0.0, -1.0, math.nan, math.inf])
def test_transfer_magnitude_rejects_invalid_cutoff(fc_hz):
    with pytest.raises(ValueError, match="fc_hz must be finite and positive"):
        butterworth_transfer_magnitude(2, fc_hz, 1000.0)


@pytest.mark.parametrize("frequency", [-1.0, math.nan, math.inf])
def test_transfer_magnitude_rejects_invalid_frequency(frequency):
    with pytest.raises(ValueError, match="freq_hz must be finite and non-negative"):
        butterworth_transfer_magnitude(2, 1000.0, frequency)


def test_butterworth_calculations_preserve_valid_inputs():
    c1, c2 = butterworth_sallen_key_lowpass(1000.0, 10000.0)

    assert c1 > c2 > 0
    assert butterworth_transfer_magnitude(2, 1000.0, 1000.0) == pytest.approx(
        1 / math.sqrt(2)
    )
