import pytest

from app.simulation.core.matrix_utils import vector_norm


@pytest.mark.parametrize(
    ("vector", "expected"),
    [
        ([3.0, 4.0], 5.0),
        ([1e200], 1e200),
        ([1e-200], 1e-200),
        ([], 0.0),
    ],
)
def test_vector_norm_handles_values_across_magnitudes(vector, expected):
    assert vector_norm(vector) == expected
