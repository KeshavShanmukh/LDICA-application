import pytest

from app.simulation.digital.ic_sync_counters_74160_163 import IC74162DecadeCounter


def test_74162_counts_through_decade_and_rolls_over():
    counter = IC74162DecadeCounter()
    assert [counter.clock_step()[0] for _ in range(11)] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1]


def test_74162_holds_when_either_enable_is_low():
    counter = IC74162DecadeCounter()
    counter.clock_step()

    assert counter.clock_step(enp=0) == (1, 0)
    assert counter.clock_step(ent=0) == (1, 0)


def test_74162_loads_and_clears_synchronously():
    counter = IC74162DecadeCounter()

    assert counter.clock_step(load_n=0, d_in=7) == (7, 0)
    assert counter.clock_step(clr_n=0, load_n=0, d_in=4) == (0, 0)


def test_74162_terminal_count_output_tracks_ninth_count_and_ent():
    counter = IC74162DecadeCounter()

    assert counter.clock_step(load_n=0, d_in=9) == (9, 1)
    assert counter.clock_step(load_n=0, d_in=9, ent=0) == (9, 0)


def test_74162_rejects_non_bcd_parallel_load():
    counter = IC74162DecadeCounter()

    with pytest.raises(ValueError, match="d_in must be a valid BCD digit"):
        counter.clock_step(load_n=0, d_in=10)
