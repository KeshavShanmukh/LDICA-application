import pytest

from app.simulation.converters.dac_binary_weighted import binary_weighted_dac_output
from app.simulation.converters.dac_r2r_ladder import r2r_ladder_dac_voltage


@pytest.mark.parametrize(
    ("convert", "args"),
    [
        (binary_weighted_dac_output, (5.0, 1.0, 1.0)),
        (r2r_ladder_dac_voltage, (5.0,)),
    ],
)
@pytest.mark.parametrize("bit", [-1, 2, 0.5, "1"])
def test_dac_converters_reject_invalid_bit_values(convert, args, bit):
    with pytest.raises(ValueError, match="digital_bits must contain only 0 or 1"):
        convert([bit], *args)


def test_binary_weighted_dac_converts_valid_bits():
    assert binary_weighted_dac_output([1, 0, 1], 8.0, 1.0, 1.0) == -10.0


def test_r2r_ladder_dac_converts_valid_bits():
    assert r2r_ladder_dac_voltage([1, 0, 1], 8.0) == -5.0
