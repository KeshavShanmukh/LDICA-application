import pytest

from app.simulation.digital.ic_mux_74151_153 import ic74151_mux, ic74153_dual_mux


def test_74151_select_and_output_remain_valid():
    assert ic74151_mux([0, 1, 0, 1, 1, 0, 1, 0], 1, 0, 1) == (0, 1)


@pytest.mark.parametrize("data", [[], [0] * 7, [0] * 7 + [2]])
def test_74151_rejects_invalid_data(data):
    with pytest.raises(ValueError):
        ic74151_mux(data, 0, 0, 0)


def test_74151_rejects_invalid_select():
    with pytest.raises(ValueError):
        ic74151_mux([0] * 8, 2, 0, 0)


def test_74153_rejects_wrong_width_and_invalid_binary():
    with pytest.raises(ValueError):
        ic74153_dual_mux([0, 1], 0, 0)
    with pytest.raises(ValueError):
        ic74153_dual_mux([0, 1, 2, 0], 0, 0)
