import pytest

from app.simulation.memory.sram_architecture import SRAMModule


@pytest.mark.parametrize("address", [-1, 4])
def test_sram_rejects_out_of_range_reads(address):
    sram = SRAMModule(num_words=4)

    with pytest.raises(IndexError, match="SRAM address out of range"):
        sram.access(address=address)


def test_sram_rejects_out_of_range_write_without_aliasing_valid_word():
    sram = SRAMModule(num_words=4)
    sram.access(address=0, data_in=0x5A, we_n=0)

    with pytest.raises(IndexError, match="SRAM address out of range"):
        sram.access(address=4, data_in=0xA5, we_n=0)

    assert sram.access(address=0) == 0x5A


def test_deselected_sram_ignores_out_of_range_address():
    sram = SRAMModule(num_words=4)

    assert sram.access(address=4, cs_n=1) is None
