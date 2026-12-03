import json
from types import SimpleNamespace

import pytest

from app.routes.practicals import DEFAULT_RUBRIC, _rubric_for


@pytest.mark.parametrize(
    "rubric",
    [
        [{"key": ["invalid"], "label": "Criterion", "max": 4}],
        [{"key": "criterion", "max": 4}],
        [{"key": "criterion", "label": "Criterion", "max": True}],
        [
            {"key": "criterion", "label": "First criterion", "max": 4},
            {"key": "criterion", "label": "Duplicate criterion", "max": 5},
        ],
    ],
)
def test_invalid_stored_rubric_falls_back_to_default(rubric):
    assignment = SimpleNamespace(rubric_json=json.dumps(rubric))

    assert _rubric_for(assignment) == DEFAULT_RUBRIC


def test_valid_stored_rubric_is_preserved():
    rubric = [{"key": "method", "label": "Method", "max": 5}]
    assignment = SimpleNamespace(rubric_json=json.dumps(rubric))

    assert _rubric_for(assignment) == rubric
