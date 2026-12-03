from scripts.generator.analog_generators import generate_matrix_utils_code


def test_generated_vector_norm_is_stable_across_magnitudes():
    namespace = {}
    source = generate_matrix_utils_code()
    exec(compile(source, "<generated-matrix-utils>", "exec"), namespace)

    vector_norm = namespace["vector_norm"]
    assert vector_norm([3.0, 4.0]) == 5.0
    assert vector_norm([1e200]) == 1e200
    assert vector_norm([1e-200]) == 1e-200
    assert vector_norm([]) == 0.0
