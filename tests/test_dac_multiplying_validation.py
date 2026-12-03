import pytest

from app.simulation.converters.dac_multiplying import multiplying_dac_output


@pytest.mark.parametrize("max_code", [0, -1, 1.5, True])
def test_multiplying_dac_rejects_invalid_max_code(max_code):
    with pytest.raises(ValueError, match="max_code must be a positive integer"):
        multiplying_dac_output(0, max_code, 4.0)


@pytest.mark.parametrize("digital_code", [-1, 11, 1.5, True])
def test_multiplying_dac_rejects_code_outside_range(digital_code):
    with pytest.raises(
        ValueError,
        match="digital_code must be an integer between 0 and max_code",
    ):
        multiplying_dac_output(digital_code, 10, 4.0)


def test_multiplying_dac_scales_valid_codes_within_range():
    assert multiplying_dac_output(5, 10, 4.0) == 2.0
    assert multiplying_dac_output(10, 10, 4.0) == 4.0
