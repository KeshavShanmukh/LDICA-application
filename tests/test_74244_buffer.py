import pytest

from app.simulation.digital.ic_bus_transceivers_74244_245 import ic74244_buffer


def test_74244_buffers_both_enabled_nibbles():
    inputs = [0, 1, 0, 1, 1, 0, 1, 0]

    assert ic74244_buffer(inputs) == inputs


def test_74244_enables_each_group_independently():
    inputs = [0, 1, 0, 1, 1, 0, 1, 0]

    assert ic74244_buffer(inputs, oe1_n=1) == [None] * 4 + inputs[4:]
    assert ic74244_buffer(inputs, oe2_n=1) == inputs[:4] + [None] * 4
    assert ic74244_buffer(inputs, oe1_n=1, oe2_n=1) == [None] * 8


@pytest.mark.parametrize(
    ("inputs", "oe1_n", "oe2_n"),
    [([1] * 7, 0, 0), ([1] * 9, 0, 0), ([1] * 7 + [2], 0, 0), ([1] * 8, 2, 0)],
)
def test_74244_rejects_malformed_inputs(inputs, oe1_n, oe2_n):
    with pytest.raises(ValueError):
        ic74244_buffer(inputs, oe1_n=oe1_n, oe2_n=oe2_n)
