from app.simulation.core.matrix_utils import matrix_multiply
from scripts.generator.analog_generators import generate_matrix_utils_code


def _assert_cancellation_residual_is_preserved(multiply):
    assert multiply([[1.0, 2.0], [3.0, 4.0]], [[5.0], [6.0]]) == [[17.0], [39.0]]
    assert multiply([[1e16, 1.0, -1e16]], [[1.0], [1.0], [1.0]]) == [[1.0]]


def test_matrix_multiply_preserves_small_cancellation_residual():
    _assert_cancellation_residual_is_preserved(matrix_multiply)


def test_generated_matrix_multiply_preserves_small_cancellation_residual():
    namespace = {}
    source = generate_matrix_utils_code()
    exec(compile(source, "<generated-matrix-utils>", "exec"), namespace)

    _assert_cancellation_residual_is_preserved(namespace["matrix_multiply"])
