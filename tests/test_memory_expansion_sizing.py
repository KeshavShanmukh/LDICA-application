import pytest

from app.simulation.memory.memory_expansion import (
    address_decoder_lines,
    compute_chips_required_capacity,
    compute_chips_required_word_length,
)


@pytest.mark.parametrize(
    ("target_bits", "chip_bits", "expected"),
    [(16, 8, 2), (17, 8, 3), (0, 8, 0)],
)
def test_word_length_expansion_rounds_up(target_bits, chip_bits, expected):
    assert compute_chips_required_word_length(target_bits, chip_bits) == expected


@pytest.mark.parametrize(
    ("target_words", "chip_words", "expected"),
    [(16, 8, 2), (17, 8, 3), (0, 8, 0)],
)
def test_capacity_expansion_rounds_up(target_words, chip_words, expected):
    assert compute_chips_required_capacity(target_words, chip_words) == expected


@pytest.mark.parametrize(
    ("target_words", "chip_words", "expected"),
    [(8, 4, 1), (9, 4, 2), (0, 4, 0)],
)
def test_decoder_lines_cover_every_required_chip(target_words, chip_words, expected):
    assert address_decoder_lines(target_words, chip_words) == expected


@pytest.mark.parametrize(
    ("sizing_function", "target", "capacity"),
    [
        (compute_chips_required_word_length, -1, 8),
        (compute_chips_required_word_length, 1, 0),
        (compute_chips_required_capacity, -1, 8),
        (compute_chips_required_capacity, 1, 0),
        (address_decoder_lines, -1, 8),
        (address_decoder_lines, 1, 0),
    ],
)
def test_memory_expansion_rejects_invalid_sizes(sizing_function, target, capacity):
    with pytest.raises(ValueError):
        sizing_function(target, capacity)
