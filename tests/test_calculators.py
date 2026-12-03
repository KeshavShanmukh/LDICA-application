import pytest

from app.services.calculators import (
    CalculatorInputError,
    inverting_gain,
    non_inverting_gain,
    rc_cutoff,
)


@pytest.mark.parametrize("value", ["nan", "inf", "-inf"])
def test_positive_component_inputs_must_be_finite(value):
    with pytest.raises(CalculatorInputError, match="must be finite"):
        rc_cutoff(value, "1e-6")


@pytest.mark.parametrize("value", ["nan", "inf", "-inf"])
@pytest.mark.parametrize("calculator", [inverting_gain, non_inverting_gain])
def test_optional_input_voltage_must_be_finite(value, calculator):
    with pytest.raises(CalculatorInputError, match="must be finite"):
        calculator("1000", "1000", value)
