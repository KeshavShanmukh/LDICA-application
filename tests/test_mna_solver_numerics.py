import pytest

from app.simulation.core.mna_solver import MNASolver


def test_solver_handles_well_conditioned_circuit_with_small_conductances():
    solver = MNASolver(num_nodes=2)
    solver.add_resistor("R1", 1, 0, 1e13)
    solver.add_resistor("R2", 2, 0, 1e13)
    solver.add_resistor("R12", 1, 2, 1e13)
    solver.add_current_source("I1", 0, 1, 1e-13)

    voltages = solver.solve_dc()

    assert voltages == pytest.approx([2 / 3, 1 / 3])
