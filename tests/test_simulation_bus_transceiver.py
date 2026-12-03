from __future__ import annotations

import pytest

from app.simulation.digital.ic_bus_transceivers_74244_245 import ic74245_transceiver


@pytest.mark.parametrize(
    ("dir_pin", "expected"),
    [
        (0, (0x55, None)),
        (1, (None, 0xAA)),
    ],
)
def test_74245_transceiver_routes_valid_eight_bit_data(dir_pin, expected):
    assert ic74245_transceiver(0xAA, 0x55, dir_pin) == expected


@pytest.mark.parametrize("oe_n", [0, 1])
def test_74245_transceiver_rejects_non_binary_control_pins(oe_n):
    with pytest.raises(ValueError, match="dir_pin"):
        ic74245_transceiver(0xAA, 0x55, 2, oe_n)
    with pytest.raises(ValueError, match="oe_n"):
        ic74245_transceiver(0xAA, 0x55, 0, 2)


@pytest.mark.parametrize("data", [-1, 256, 1.5])
def test_74245_transceiver_rejects_data_outside_eight_bit_integer_range(data):
    with pytest.raises(ValueError, match="data_a"):
        ic74245_transceiver(data, 0x55, 0)
    with pytest.raises(ValueError, match="data_b"):
        ic74245_transceiver(0xAA, data, 0)
