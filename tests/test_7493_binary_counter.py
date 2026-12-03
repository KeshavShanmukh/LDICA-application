from app.simulation.digital.ic_ripple_counters_7490_93 import IC7493BinaryCounter


def test_7493_counts_through_all_sixteen_binary_states():
    counter = IC7493BinaryCounter()

    assert [counter.clock_pulse() for _ in range(17)] == list(range(1, 16)) + [0, 1]


def test_7493_resets_when_both_reset_inputs_are_asserted():
    counter = IC7493BinaryCounter()
    counter.clock_pulse()
    counter.clock_pulse()

    assert counter.clock_pulse(r0_1=1, r0_2=1) == 0
    assert counter.clock_pulse() == 1
