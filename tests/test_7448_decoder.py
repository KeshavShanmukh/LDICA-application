import pytest

from app.simulation.digital.ic_display_7447_7448 import ic7448_decode


@pytest.mark.parametrize(
    ("digit", "segments"),
    [
        (0, [1, 1, 1, 1, 1, 1, 0]),
        (1, [0, 1, 1, 0, 0, 0, 0]),
        (2, [1, 1, 0, 1, 1, 0, 1]),
        (8, [1, 1, 1, 1, 1, 1, 1]),
    ],
)
def test_7448_decodes_active_high_common_cathode_digits(digit, segments):
    assert ic7448_decode(digit) == segments


@pytest.mark.parametrize("digit", [-1, 10, 15])
def test_7448_blanks_invalid_bcd_digits(digit):
    assert ic7448_decode(digit) == [0] * 7
