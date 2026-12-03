from app.simulation.digital.ic_latches_74373_374 import IC74374Register


def test_74374_captures_eight_bit_data_on_clock_edge():
    register = IC74374Register()

    assert register.clock_edge(0x15A) == 0x5A
    assert register.q == 0x5A


def test_74374_output_enable_controls_visibility_not_capture():
    register = IC74374Register()

    assert register.clock_edge(0xA5, oe_n=1) is None
    assert register.q == 0xA5
    assert register.clock_edge(0x3C) == 0x3C
