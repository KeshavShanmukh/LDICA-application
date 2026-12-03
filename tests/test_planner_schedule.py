from datetime import date
from types import SimpleNamespace

from app.routes.planner import build_schedule


def test_long_topic_segments_respect_daily_minutes():
    topic = SimpleNamespace(id=1, title="Operational amplifier")

    tasks, study_days, over_capacity = build_schedule(
        [topic],
        date(2026, 1, 5),
        date(2026, 1, 6),
        daily_minutes=30,
        days={0, 1},
        pace="balanced",
        completed_ids=set(),
    )

    assert len(study_days) == 2
    assert sum(task["minutes"] for task in tasks) == 40
    assert max(task["minutes"] for task in tasks) <= 30
    assert over_capacity == 0
