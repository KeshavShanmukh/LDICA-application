import pytest

from app.services.calculators import (
    CalculatorInputError,
    inverting_gain,
    non_inverting_gain,
    rc_cutoff,
)


@pytest.mark.parametrize("value", [float("nan"), float("inf"), float("-inf"), "1e309"])
def test_positive_calculator_inputs_must_be_finite(value):
    with pytest.raises(CalculatorInputError, match="finite"):
        rc_cutoff(value, 1)


@pytest.mark.parametrize("calculator", [inverting_gain, non_inverting_gain])
@pytest.mark.parametrize("voltage", [float("nan"), float("inf"), float("-inf")])
def test_input_voltage_must_be_finite(calculator, voltage):
    with pytest.raises(CalculatorInputError, match="finite"):
        calculator(2, 1, voltage)


def test_zero_input_voltage_remains_valid():
    assert inverting_gain(2, 1, 0)["output_voltage"] == 0
