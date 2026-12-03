import math

import pytest

from app.simulation.core.mna_solver import MNASolver


@pytest.mark.parametrize("resistance", [0.0, -1.0, math.nan, math.inf, -math.inf])
def test_solver_rejects_invalid_resistance_when_added(resistance):
    solver = MNASolver(num_nodes=1)

    with pytest.raises(ValueError, match="Resistance must be finite and positive"):
        solver.add_resistor("R1", 1, 0, resistance)


@pytest.mark.parametrize("voltage", [math.nan, math.inf, -math.inf])
def test_solver_rejects_non_finite_voltage_source_when_added(voltage):
    solver = MNASolver(num_nodes=1)

    with pytest.raises(ValueError, match="Voltage must be finite"):
        solver.add_voltage_source("V1", 1, 0, voltage)


@pytest.mark.parametrize("current", [math.nan, math.inf, -math.inf])
def test_solver_rejects_non_finite_current_source_when_added(current):
    solver = MNASolver(num_nodes=1)

    with pytest.raises(ValueError, match="Current must be finite"):
        solver.add_current_source("I1", 1, 0, current)


def test_solver_accepts_finite_component_values():
    solver = MNASolver(num_nodes=1)

    solver.add_resistor("R1", 1, 0, 1000.0)
    solver.add_voltage_source("V1", 1, 0, 5.0)
    solver.add_current_source("I1", 1, 0, 0.001)
