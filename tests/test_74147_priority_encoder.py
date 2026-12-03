import pytest

from app.simulation.digital.ic_encoders_74147_148 import ic74147_priority_encoder


def test_74147_encodes_active_low_decimal_inputs():
    inputs_n = [1] * 10
    inputs_n[5] = 0

    assert ic74147_priority_encoder(inputs_n) == [1, 0, 1, 0]


def test_74147_selects_highest_active_input():
    inputs_n = [1] * 10
    inputs_n[3] = 0
    inputs_n[8] = 0

    assert ic74147_priority_encoder(inputs_n) == [0, 1, 1, 1]


def test_74147_returns_all_high_when_no_input_is_active():
    assert ic74147_priority_encoder([1] * 10) == [1, 1, 1, 1]
    assert ic74147_priority_encoder([0] + [1] * 9) == [1, 1, 1, 1]


@pytest.mark.parametrize("inputs_n", [[1] * 9, [1] * 11, [1] * 9 + [2]])
def test_74147_rejects_malformed_input_vectors(inputs_n):
    with pytest.raises(ValueError, match="inputs_n must contain exactly ten binary values"):
        ic74147_priority_encoder(inputs_n)
