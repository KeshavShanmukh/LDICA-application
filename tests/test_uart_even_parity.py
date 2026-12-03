import pytest

from app.simulation.digital.ic_parity_74180 import (
    compute_uart_frame_parity_1,
    compute_uart_frame_parity_109,
)


@pytest.mark.parametrize(
    ("char_byte", "expected_parity_bit"),
    [(0x00, 0), (0x01, 1), (0x03, 0), (0xFF, 0)],
)
def test_uart_helpers_generate_even_parity_bit(char_byte, expected_parity_bit):
    assert compute_uart_frame_parity_1(char_byte) == expected_parity_bit
    assert compute_uart_frame_parity_109(char_byte) == expected_parity_bit
