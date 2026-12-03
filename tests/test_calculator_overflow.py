import pytest

from app.services.calculators import (
    CalculatorInputError,
    inverting_gain,
    non_inverting_gain,
)


@pytest.mark.parametrize(
    ("calculator", "feedback", "input_resistance"),
    [
        (inverting_gain, 1e308, 1e-308),
        (non_inverting_gain, 1e308, 1e-308),
    ],
)
def test_amplifier_calculators_reject_overflowing_gain(
    calculator, feedback, input_resistance
):
    with pytest.raises(CalculatorInputError, match="supported numeric range"):
        calculator(feedback, input_resistance)


@pytest.mark.parametrize(
    ("calculator", "feedback", "input_resistance", "input_voltage"),
    [
        (inverting_gain, 1.5e308, 1e308, 1.5e308),
        (non_inverting_gain, 1.5e308, 1e308, 1.5e308),
    ],
)
def test_amplifier_calculators_reject_overflowing_output_voltage(
    calculator, feedback, input_resistance, input_voltage
):
    with pytest.raises(CalculatorInputError, match="supported numeric range"):
        calculator(feedback, input_resistance, input_voltage)
