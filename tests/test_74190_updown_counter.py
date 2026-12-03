import pytest

from app.simulation.digital.ic_updown_counters_74190_191 import IC74190UpDownCounter


def test_74190_counts_up_and_wraps_at_nine():
    counter = IC74190UpDownCounter()

    assert [counter.clock_step() for _ in range(10)] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]


def test_74190_counts_down_and_wraps_at_zero():
    counter = IC74190UpDownCounter()

    assert counter.clock_step(up_down_n=1) == 9


def test_74190_load_and_enable_controls():
    counter = IC74190UpDownCounter()

    assert counter.clock_step(load_n=0, d_in=7) == 7
    assert counter.clock_step(cten_n=1) == 7
    assert counter.clock_step() == 8


def test_74190_rejects_non_bcd_load():
    counter = IC74190UpDownCounter()

    with pytest.raises(ValueError, match="d_in must be a valid BCD digit"):
        counter.clock_step(load_n=0, d_in=10)
