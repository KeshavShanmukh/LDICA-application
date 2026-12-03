import pytest

from app.simulation.digital.ring_johnson_counters import (
    next_johnson_counter_state,
    next_ring_counter_state,
)


@pytest.mark.parametrize("transition", [next_ring_counter_state, next_johnson_counter_state])
def test_counter_transitions_reject_empty_state(transition):
    with pytest.raises(ValueError):
        transition([])


@pytest.mark.parametrize("transition", [next_ring_counter_state, next_johnson_counter_state])
def test_counter_transitions_reject_non_binary_state(transition):
    with pytest.raises(ValueError):
        transition([0, 2, 1])


def test_ring_counter_rotation_is_preserved():
    assert next_ring_counter_state([1, 0, 0]) == [0, 1, 0]


def test_johnson_counter_feedback_is_preserved():
    assert next_johnson_counter_state([0, 0, 1]) == [0, 0, 0]
