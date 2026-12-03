from datetime import date, timedelta
from types import SimpleNamespace

from app.routes.planner import build_schedule


def test_build_schedule_keeps_split_sessions_within_daily_limit():
    topic = SimpleNamespace(id=1, title="Analysis")
    start = date(2026, 12, 7)
    tasks, study_days, over_capacity = build_schedule(
        [topic], start, start + timedelta(days=1), 40, {0, 1}, "balanced", set()
    )

    assert [task["minutes"] for task in tasks] == [30, 15]
    assert sum(task["minutes"] for task in tasks) == 45
    assert all(task["minutes"] <= 40 for task in tasks)
    assert [task["date"] for task in tasks] == study_days
    assert over_capacity == 0
