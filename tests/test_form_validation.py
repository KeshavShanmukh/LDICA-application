import pytest

from app.extensions import db
from app.models import PracticalAssignment, User


@pytest.fixture
def signed_in_client(client, app):
    with app.app_context():
        user = User(username="form-user", email="form@example.test")
        user.set_password("test-password")
        db.session.add(user)
        db.session.commit()
        user_id = user.id

    with client.session_transaction() as session:
        session["_user_id"] = str(user_id)
        session["_fresh"] = True
    return client


@pytest.mark.parametrize("field", ["duration", "count"])
def test_mock_exam_rejects_malformed_numeric_settings(signed_in_client, field):
    form = {"unit": "all", "duration": "20", "count": "10"}
    form[field] = "not-a-number"

    response = signed_in_client.post("/assessments/mock/start", data=form)

    assert response.status_code == 400
    with signed_in_client.session_transaction() as session:
        assert "mock_exam" not in session


def test_practical_assignment_rejects_malformed_unit(signed_in_client, app):
    response = signed_in_client.post(
        "/practicals/create",
        data={
            "title": "Valid assignment",
            "instructions": "These instructions are long enough.",
            "unit_number": "not-a-number",
        },
    )

    assert response.status_code == 400
    with app.app_context():
        assert PracticalAssignment.query.count() == 0
