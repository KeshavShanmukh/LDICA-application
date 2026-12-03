import pytest

from app.services.calculators import (
    CalculatorInputError,
    converter_resolution,
    flash_adc_comparators,
    memory_capacity,
)


@pytest.mark.parametrize(
    ("calculator", "args", "position"),
    [
        (converter_resolution, (2, 5), 0),
        (memory_capacity, (2, 8), 0),
        (memory_capacity, (10, 8), 1),
        (flash_adc_comparators, (2,), 0),
    ],
)
@pytest.mark.parametrize("invalid", [2.5, True, False])
def test_bit_counts_reject_fractional_and_boolean_values(calculator, args, position, invalid):
    invalid_args = list(args)
    invalid_args[position] = invalid

    with pytest.raises(CalculatorInputError, match="whole number"):
        calculator(*invalid_args)


def test_bit_counts_accept_integer_values_and_form_strings():
    assert converter_resolution("2", 5)["levels"] == 4
    assert memory_capacity("2", "8")["total_bits"] == 32
    assert flash_adc_comparators("2")["comparators"] == 3
