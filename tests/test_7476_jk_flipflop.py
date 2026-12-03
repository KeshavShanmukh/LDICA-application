from app.simulation.digital.ic_flipflops_7474_7476 import IC7476JKFlipFlop


def test_7476_holds_sets_and_resets():
    flipflop = IC7476JKFlipFlop()

    assert flipflop.clock_edge(0, 0) == (0, 1)
    assert flipflop.clock_edge(1, 0) == (1, 0)
    assert flipflop.clock_edge(0, 1) == (0, 1)


def test_7476_toggles_when_both_jk_inputs_are_high():
    flipflop = IC7476JKFlipFlop()

    assert flipflop.clock_edge(1, 1) == (1, 0)
    assert flipflop.clock_edge(1, 1) == (0, 1)


def test_7476_active_low_preset_and_clear():
    flipflop = IC7476JKFlipFlop()

    assert flipflop.clock_edge(0, 0, pre_n=0) == (1, 0)
    assert flipflop.clock_edge(0, 0, clr_n=0) == (0, 1)
    assert flipflop.clock_edge(0, 0, pre_n=0, clr_n=0) == (1, 1)
