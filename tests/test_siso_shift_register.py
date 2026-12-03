import pytest

from app.simulation.digital.shift_registers_core import SISOShiftRegister


def test_siso_shifts_serial_data_to_output_in_order():
    register = SISOShiftRegister(size=3)

    assert [register.shift(bit) for bit in (1, 0, 1, 1)] == [0, 0, 0, 1]


@pytest.mark.parametrize("size", [0, -1, 1.5, True])
def test_siso_rejects_invalid_size(size):
    with pytest.raises(ValueError, match="size must be a positive integer"):
        SISOShiftRegister(size=size)


@pytest.mark.parametrize("serial_in", [2, 0.5])
def test_siso_rejects_non_binary_serial_input(serial_in):
    register = SISOShiftRegister(size=2)

    with pytest.raises(ValueError, match="serial_in must be a binary value"):
        register.shift(serial_in)
