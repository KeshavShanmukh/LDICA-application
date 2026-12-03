import pytest

from app.simulation.core.mna_solver import MNASolver


@pytest.mark.parametrize(
    "add_component",
    [
        lambda solver, node: solver.add_resistor("R1", node, 0, 1000.0),
        lambda solver, node: solver.add_voltage_source("V1", node, 0, 5.0),
        lambda solver, node: solver.add_current_source("I1", node, 0, 0.01),
    ],
)
@pytest.mark.parametrize("node", [-1, 2, 1.5, True])
def test_component_addition_rejects_invalid_node_references(add_component, node):
    solver = MNASolver(num_nodes=1)

    with pytest.raises(ValueError, match="Node index"):
        add_component(solver, node)


def test_component_addition_accepts_ground_and_declared_nodes():
    solver = MNASolver(num_nodes=1)

    solver.add_resistor("R1", 1, 0, 1000.0)
    solver.add_voltage_source("V1", 1, 0, 5.0)
    solver.add_current_source("I1", 0, 1, 0.01)


@pytest.mark.parametrize("num_nodes", [-1, 1.5, True])
def test_solver_rejects_invalid_node_count(num_nodes):
    with pytest.raises(ValueError, match="Number of nodes"):
        MNASolver(num_nodes)
