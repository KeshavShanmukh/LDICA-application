from datetime import date

from app.extensions import db
from app.models import StudyPlan, User


def test_planner_rejects_date_range_without_selected_study_day(app, client):
    with app.app_context():
        user = User(username="planner-user", email="planner@example.test")
        user.set_password("test-password")
        db.session.add(user)
        db.session.commit()
        user_id = user.id

    with client.session_transaction() as session:
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    today = date.today()
    unavailable_day = (today.weekday() + 1) % 7
    response = client.post(
        "/planner/",
        data={
            "start_date": today.isoformat(),
            "deadline": today.isoformat(),
            "daily_minutes": "120",
            "pace": "balanced",
            "days": [str(unavailable_day)],
        },
    )

    assert response.status_code == 200
    assert b"Choose at least one available day between the start date and deadline." in response.data
    with app.app_context():
        assert StudyPlan.query.count() == 0
