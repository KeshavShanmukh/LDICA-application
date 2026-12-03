import pytest

from app.simulation.timing.pll_demodulation import demodulate_fsk_sample


@pytest.mark.parametrize(
    ("instantaneous", "mark", "space", "expected"),
    [
        (1200.0, 1200.0, 2200.0, 1),
        (2200.0, 1200.0, 2200.0, 0),
        (2200.0, 2200.0, 1200.0, 1),
        (1200.0, 2200.0, 1200.0, 0),
        (1700.0, 1200.0, 2200.0, 1),
    ],
)
def test_fsk_sample_is_classified_by_nearest_mark_or_space_tone(
    instantaneous, mark, space, expected
):
    assert demodulate_fsk_sample(instantaneous, mark, space) == expected
