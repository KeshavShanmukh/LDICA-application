import math

import pytest

from app.simulation.timing.timer555_monostable import monostable_charge_curve


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ((0.0, 1e-6, 5.0, 1e-3), "ra_ohm must be finite and positive"),
        ((math.inf, 1e-6, 5.0, 1e-3), "ra_ohm must be finite and positive"),
        ((10_000.0, 0.0, 5.0, 1e-3), "c_farad must be finite and positive"),
        ((10_000.0, 1e-6, 0.0, 1e-3), "vcc must be finite and positive"),
        ((10_000.0, 1e-6, 5.0, -1e-3), "t_sec must be finite and non-negative"),
        ((10_000.0, 1e-6, 5.0, math.nan), "t_sec must be finite and non-negative"),
    ],
)
def test_monostable_charge_curve_rejects_invalid_inputs(args, message):
    with pytest.raises(ValueError, match=message):
        monostable_charge_curve(*args)


def test_monostable_charge_curve_preserves_valid_results():
    assert monostable_charge_curve(10_000.0, 1e-6, 5.0, 0.0) == 0.0
    assert monostable_charge_curve(10_000.0, 1e-6, 5.0, 1e-3) == pytest.approx(
        5.0 * (1.0 - math.exp(-0.1))
    )


def test_monostable_charge_curve_rejects_overflowing_time_constant():
    with pytest.raises(ValueError, match="non-finite time constant"):
        monostable_charge_curve(1e308, 1e308, 5.0, 1e-3)
