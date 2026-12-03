import pytest

from app.simulation.core.matrix_utils import matrix_multiply


@pytest.mark.parametrize(
    ("left", "right", "message"),
    [
        ([], [[1.0]], "must not be empty"),
        ([[1.0]], [], "must not be empty"),
        ([[1.0], [2.0, 3.0]], [[1.0], [2.0]], "must be rectangular"),
        ([[1.0, 2.0]], [[1.0, 2.0], [3.0]], "must be rectangular"),
        ([[1.0, 2.0]], [[1.0]], "Incompatible matrix dimensions"),
    ],
)
def test_matrix_multiply_rejects_invalid_shapes(left, right, message):
    with pytest.raises(ValueError, match=message):
        matrix_multiply(left, right)


def test_matrix_multiply_computes_rectangular_matrices():
    assert matrix_multiply([[1.0, 2.0], [3.0, 4.0]], [[5.0], [6.0]]) == [
        [17.0],
        [39.0],
    ]
