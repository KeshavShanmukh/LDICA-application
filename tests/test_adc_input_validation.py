import pytest

from app.simulation.converters.adc_flash import flash_adc_convert
from app.simulation.converters.adc_sar import sar_adc_convert


@pytest.mark.parametrize("convert", [flash_adc_convert, sar_adc_convert])
@pytest.mark.parametrize("bits", [-1, 0, 1.5, True])
def test_adc_converters_reject_invalid_bit_depth(convert, bits):
    with pytest.raises(ValueError, match="bits must be a positive integer"):
        convert(vin=1.0, v_ref=5.0, bits=bits)
