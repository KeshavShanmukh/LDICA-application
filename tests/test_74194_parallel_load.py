import pytest

from app.simulation.digital.ic_shift_74194 import IC74194ShiftRegister


@pytest.mark.parametrize("parallel_in", [[1, 0, 1], [1, 0, 1, 0, 1], [1, 0, 2, 0], [1, 0, 0.5, 0]])
def test_74194_rejects_malformed_parallel_load_without_changing_state(parallel_in):
    register = IC74194ShiftRegister()
    register.clock_step(1, 1, [1, 0, 1, 0])

    with pytest.raises(ValueError, match="parallel_in must contain exactly four bits"):
        register.clock_step(1, 1, parallel_in)

    assert register.q == [1, 0, 1, 0]


def test_74194_accepts_four_bit_parallel_load():
    register = IC74194ShiftRegister()

    assert register.clock_step(1, 1, [1, 0, 1, 0]) == [1, 0, 1, 0]
