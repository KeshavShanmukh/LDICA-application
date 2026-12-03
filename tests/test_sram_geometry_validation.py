import pytest

from app.simulation.memory.sram_architecture import SRAMModule


@pytest.mark.parametrize("num_words", [0, -1, 1.5, True])
def test_sram_rejects_invalid_word_count(num_words):
    with pytest.raises(ValueError, match="num_words must be a positive integer"):
        SRAMModule(num_words=num_words)


@pytest.mark.parametrize("word_bits", [0, -1, 2.5, True])
def test_sram_rejects_invalid_word_width(word_bits):
    with pytest.raises(ValueError, match="word_bits must be a positive integer"):
        SRAMModule(word_bits=word_bits)


def test_sram_accepts_positive_integer_geometry():
    sram = SRAMModule(num_words=4, word_bits=8)

    assert len(sram.memory) == 4
    assert sram.word_bits == 8
