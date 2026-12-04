import csv
import io

import pytest

from app.extensions import db
from app.models import ConceptMastery, User


@pytest.mark.parametrize("title", ['=1+1', '  @SUM(1,1)', '\t=1+1'])
def test_analytics_csv_neutralizes_spreadsheet_formulas(client, app, title):
    with app.app_context():
        user = User(username="learner", email="learner@example.com")
        user.set_password("test-password")
        db.session.add(user)
        db.session.flush()
        db.session.add(ConceptMastery(
            user_id=user.id,
            concept_key="test-concept",
            concept_title=title,
            unit_number=1,
            attempts=1,
            correct_count=1,
            mastery_score=100,
        ))
        db.session.commit()

    login_response = client.post(
        "/auth/login",
        data={"email": "learner@example.com", "password": "test-password"},
    )
    assert login_response.status_code == 302

    response = client.get("/analytics/export.csv")
    assert response.status_code == 200
    rows = list(csv.reader(io.StringIO(response.get_data(as_text=True).lstrip("\ufeff"))))
    concept_row = next(row for row in rows if row and row[0] == "'" + title)
    assert concept_row[1:5] == ["1", "1", "100", "100"]
