from datetime import date

from app.extensions import db
from app.models import StudyPlan, StudyTask, Topic, User


def test_calendar_export_uses_crlf_and_escapes_text(client, app):
    study_date = date.today()
    with app.app_context():
        user = User(username="calendar-user", email="calendar@example.test")
        user.set_password("test-password")
        db.session.add(user)
        db.session.flush()

        topic = Topic.query.first()
        topic.title = "Analog, filter;\ncontinued\\path"
        plan = StudyPlan(
            user_id=user.id,
            start_date=study_date,
            deadline=study_date,
            daily_minutes=60,
            available_days=[study_date.weekday()],
            pace="balanced",
            active=True,
        )
        db.session.add(plan)
        db.session.flush()
        db.session.add(StudyTask(
            plan_id=plan.id,
            topic_id=topic.id,
            scheduled_date=study_date,
            estimated_minutes=30,
            sequence_number=1,
        ))
        db.session.commit()
        user_id = user.id

    with client.session_transaction() as session:
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    response = client.get("/planner/calendar.ics")
    body = response.get_data(as_text=True)

    assert response.status_code == 200
    assert body.endswith("END:VCALENDAR\r\n")
    assert body.count("\n") == body.count("\r\n")
    expected_summary = r"SUMMARY:Analog\, filter\;\ncontinued\\path" + "\r\n"
    assert expected_summary in body, repr(body.splitlines())
