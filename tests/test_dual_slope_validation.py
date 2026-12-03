import math

import pytest

from app.simulation.converters.adc_dual_slope import dual_slope_integrate


@pytest.mark.parametrize("reference", [0.0, -1.0, math.nan, math.inf])
def test_dual_slope_rejects_invalid_reference(reference):
    with pytest.raises(ValueError, match="v_ref must be finite and positive"):
        dual_slope_integrate(1.0, reference)


@pytest.mark.parametrize("input_voltage", [math.nan, math.inf, -math.inf])
def test_dual_slope_rejects_non_finite_input(input_voltage):
    with pytest.raises(ValueError, match="vin must be finite"):
        dual_slope_integrate(input_voltage, 5.0)


@pytest.mark.parametrize("counts", [0, -1, 1.5, True])
def test_dual_slope_rejects_invalid_runup_counts(counts):
    with pytest.raises(ValueError, match="n_counts_runup must be a positive integer"):
        dual_slope_integrate(1.0, 5.0, counts)


def test_dual_slope_preserves_valid_integral_result():
    assert dual_slope_integrate(2.0, 5.0, 1000) == 400
