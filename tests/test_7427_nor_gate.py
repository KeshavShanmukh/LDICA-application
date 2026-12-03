import pytest

from app.simulation.digital.ic_gates_multi import ic7427_triple_3input_nor


@pytest.mark.parametrize(
    ("inputs", "expected"),
    [
        ((0, 0, 0), 1),
        ((0, 0, 1), 0),
        ((0, 1, 0), 0),
        ((0, 1, 1), 0),
        ((1, 0, 0), 0),
        ((1, 0, 1), 0),
        ((1, 1, 0), 0),
        ((1, 1, 1), 0),
    ],
)
def test_7427_three_input_nor_truth_table(inputs, expected):
    assert ic7427_triple_3input_nor(*inputs) == expected
