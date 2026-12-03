import pytest

from app.simulation.digital.ic_shift_74194 import IC74195ShiftRegister


def test_74195_parallel_load_and_shift():
    reg = IC74195ShiftRegister()

    assert reg.clock_step(0, 0, [1, 0, 1, 1]) == [1, 0, 1, 1]
    assert reg.clock_step(1, 1, []) == [1, 1, 0, 1]
    assert reg.clock_step(1, 0, []) == [0, 1, 1, 0]


def test_74195_clear_is_synchronous_and_active_low():
    reg = IC74195ShiftRegister()
    reg.clock_step(0, 0, [1, 1, 1, 1])

    assert reg.clock_step(1, 1, [], clr_n=0) == [0, 0, 0, 0]


@pytest.mark.parametrize("parallel_in", [[], [1, 0, 1], [1, 0, 2, 1]])
def test_74195_rejects_invalid_parallel_load(parallel_in):
    reg = IC74195ShiftRegister()

    with pytest.raises(ValueError):
        reg.clock_step(0, 0, parallel_in)


def test_74195_rejects_invalid_serial_input():
    reg = IC74195ShiftRegister()

    with pytest.raises(ValueError):
        reg.clock_step(1, 2, [])
