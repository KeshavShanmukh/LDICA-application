from app.extensions import db
from app.models import LearningPreference, User


def test_invalid_reminder_style_preserves_existing_preferences(app, client):
    with app.app_context():
        user = User(username="learner", email="learner@example.com")
        user.set_password("test-password")
        db.session.add(user)
        db.session.flush()
        preference = LearningPreference(
            user_id=user.id,
            daily_goal_minutes=45,
            preferred_session_minutes=20,
            preferred_unit=2,
            reminder_style="focused",
        )
        db.session.add(preference)
        db.session.commit()
        preference_id = preference.id

    client.post(
        "/auth/login",
        data={"email": "learner@example.com", "password": "test-password"},
    )
    response = client.post(
        "/mastery/preferences",
        data={
            "daily_goal_minutes": "60",
            "preferred_session_minutes": "30",
            "preferred_unit": "3",
            "reminder_style": "unexpected",
        },
        follow_redirects=True,
    )

    assert b"Choose a valid study prompt style." in response.data
    with app.app_context():
        preference = db.session.get(LearningPreference, preference_id)
        assert preference.daily_goal_minutes == 45
        assert preference.preferred_session_minutes == 20
        assert preference.preferred_unit == 2
        assert preference.reminder_style == "focused"
