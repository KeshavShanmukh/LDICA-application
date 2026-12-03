import math

import pytest

from app.simulation.timing.timer556_dual import dual_timer_sequential_delay


@pytest.mark.parametrize(
    ("delays", "message"),
    [
        ((-1.0, 2.0), "delay1_sec must be finite and non-negative"),
        ((1.0, -2.0), "delay2_sec must be finite and non-negative"),
        ((math.nan, 1.0), "delay1_sec must be finite and non-negative"),
        ((1.0, math.inf), "delay2_sec must be finite and non-negative"),
        ((1e308, 1e308), "Combined delay must be finite"),
    ],
)
def test_dual_timer_rejects_invalid_sequential_delays(delays, message):
    with pytest.raises(ValueError, match=message):
        dual_timer_sequential_delay(*delays)


def test_dual_timer_sums_finite_non_negative_delays():
    assert dual_timer_sequential_delay(0.0, 1.25) == 1.25
