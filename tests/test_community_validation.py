import pytest

from app.extensions import db
from app.models import PeerQuizChallenge, StudyGroup, StudyGroupMember, User


@pytest.mark.parametrize(
    ("field", "value"),
    [("unit_number", "not-a-number"), ("question_count", "not-a-number")],
)
def test_invalid_challenge_numbers_do_not_create_default_challenges(
    client, app, field, value
):
    with app.app_context():
        user = User(username="challenge-owner", email="challenge@example.test")
        user.set_password("test-password")
        db.session.add(user)
        db.session.flush()
        group = StudyGroup(
            name="Study group",
            join_code="CHALLENGE1",
            owner_id=user.id,
        )
        db.session.add(group)
        db.session.flush()
        db.session.add(
            StudyGroupMember(group_id=group.id, user_id=user.id, role="owner")
        )
        db.session.commit()
        user_id, group_id = user.id, group.id

    with client.session_transaction() as session:
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    form = {"title": "New challenge", "unit_number": "0", "question_count": "5"}
    form[field] = value
    response = client.post(f"/community/{group_id}/challenges", data=form)

    assert response.status_code == 302
    with app.app_context():
        assert PeerQuizChallenge.query.count() == 0
