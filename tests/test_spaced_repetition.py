from datetime import datetime, timezone

import pytest

from app.services.spaced_repetition import schedule_next_review


@pytest.mark.parametrize("field", ["repetitions", "interval_days"])
@pytest.mark.parametrize("value", [1.5, True, "2", -1])
def test_schedule_rejects_invalid_integer_state(field, value):
    with pytest.raises(ValueError, match=field):
        schedule_next_review("good", **{field: value})


@pytest.mark.parametrize("value", [True, float("nan"), float("inf"), float("-inf")])
def test_schedule_rejects_invalid_ease_factor(value):
    with pytest.raises(ValueError, match="ease_factor"):
        schedule_next_review("good", ease_factor=value)


def test_schedule_accepts_valid_review_state_and_clamps_ease():
    now = datetime(2026, 1, 1, tzinfo=timezone.utc)

    decision = schedule_next_review(
        "good", repetitions=2, interval_days=3, ease_factor=4.0, now=now
    )

    assert decision.repetitions == 3
    assert decision.interval_days == 9
    assert decision.ease_factor == 3.0
    assert decision.due_at == datetime(2026, 1, 10, tzinfo=timezone.utc)
