import pytest

from app.simulation.digital.ic_alu_74181 import ic74181_alu


@pytest.mark.parametrize(
    ("selector", "without_carry", "with_carry"),
    [
        (0, 10, 11),
        (1, 13, 14),
        (2, 6, 7),
        (3, 15, 0),
        (4, 2, 3),
        (5, 3, 4),
        (6, 6, 7),
        (7, 7, 8),
        (8, 12, 13),
        (9, 13, 14),
        (10, 0, 1),
        (11, 2, 1),
        (12, 4, 5),
        (13, 5, 6),
        (14, 8, 9),
        (15, 10, 9),
    ],
)
def test_74181_arithmetic_selector_functions(selector, without_carry, with_carry):
    assert ic74181_alu(10, 3, selector, mode_m=0, c_in_n=1)[0] == without_carry
    assert ic74181_alu(10, 3, selector, mode_m=0, c_in_n=0)[0] == with_carry
