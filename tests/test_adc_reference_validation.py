import math

import pytest

from app.simulation.converters.adc_flash import flash_adc_convert
from app.simulation.converters.adc_sar import sar_adc_convert


@pytest.mark.parametrize("convert", [flash_adc_convert, sar_adc_convert])
@pytest.mark.parametrize("reference", [0.0, -1.0, math.nan, math.inf])
def test_adcs_reject_invalid_reference_voltage(convert, reference):
    with pytest.raises(ValueError, match="v_ref must be finite and positive"):
        convert(1.0, reference, 8)


@pytest.mark.parametrize("convert", [flash_adc_convert, sar_adc_convert])
@pytest.mark.parametrize("vin", [math.nan, math.inf, -math.inf])
def test_adcs_reject_non_finite_input_voltage(convert, vin):
    with pytest.raises(ValueError, match="vin must be finite"):
        convert(vin, 5.0, 8)
