from datetime import datetime, timedelta, timezone

from app.extensions import db
from app.models import MasteryResponse, User
from app.routes import analytics


def test_weekly_trend_covers_28_calendar_days_through_today(app, monkeypatch):
    fixed_now = datetime(2026, 1, 29, 12, tzinfo=timezone.utc)

    class FrozenDateTime(datetime):
        @classmethod
        def now(cls, tz=None):
            return fixed_now.astimezone(tz) if tz else fixed_now.replace(tzinfo=None)

    monkeypatch.setattr(analytics, "datetime", FrozenDateTime)

    with app.app_context():
        user = User(username="analytics-user", email="analytics@example.test")
        user.set_password("test-password")
        db.session.add(user)
        db.session.flush()

        today = fixed_now.date()
        for day_offset in (27, 0, 28):
            db.session.add(MasteryResponse(
                user_id=user.id,
                question_key=f"question-{day_offset}",
                concept_key=f"concept-{day_offset}",
                unit_number=1,
                correct_index=0,
                is_correct=True,
                created_at=datetime.combine(
                    today - timedelta(days=day_offset),
                    datetime.min.time(),
                    tzinfo=timezone.utc,
                ),
            ))
        db.session.commit()

        weeks = analytics._snapshot(user.id)["weeks"]

        assert sum(week["attempts"] for week in weeks) == 2
        assert weeks[0]["attempts"] == 1
        assert weeks[-1]["attempts"] == 1
