import math

import pytest

from app.simulation.analog.sample_and_hold import (
    calculate_acquisition_time,
    calculate_droop_rate,
)


@pytest.mark.parametrize("capacitance", [0.0, -1.0, math.nan, math.inf])
def test_acquisition_time_requires_finite_positive_capacitance(capacitance):
    with pytest.raises(ValueError, match="Hold capacitance must be finite and positive"):
        calculate_acquisition_time(capacitance)


@pytest.mark.parametrize("resistance", [0.0, -1.0, math.nan, math.inf])
def test_acquisition_time_requires_finite_positive_resistance(resistance):
    with pytest.raises(ValueError, match="On resistance must be finite and positive"):
        calculate_acquisition_time(1.0, resistance)


@pytest.mark.parametrize("bits", [0, -1, 2.5, True])
def test_acquisition_time_requires_positive_integer_accuracy(bits):
    with pytest.raises(ValueError, match="Accuracy bits must be a positive integer"):
        calculate_acquisition_time(1.0, bits_accuracy=bits)


@pytest.mark.parametrize("capacitance", [0.0, -1.0, math.nan, math.inf])
def test_droop_rate_requires_finite_positive_capacitance(capacitance):
    with pytest.raises(ValueError, match="Hold capacitance must be finite and positive"):
        calculate_droop_rate(1.0, capacitance)


@pytest.mark.parametrize("leakage_current", [math.nan, math.inf, -math.inf])
def test_droop_rate_requires_finite_leakage_current(leakage_current):
    with pytest.raises(ValueError, match="Leakage current must be finite"):
        calculate_droop_rate(leakage_current, 1.0)


def test_valid_sample_and_hold_parameters_keep_existing_calculations():
    assert calculate_acquisition_time(1.0, 100.0, 12) == pytest.approx(
        100.0e-9 * 13 * 0.69315
    )
    assert calculate_droop_rate(2.0, 1.0) == pytest.approx(2.0)
