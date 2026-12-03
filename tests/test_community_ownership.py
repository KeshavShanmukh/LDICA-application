from app.extensions import db
from app.models import StudyGroup, StudyGroupMember, User


def test_group_owner_can_transfer_ownership_and_leave(client, app):
    with app.app_context():
        owner = User(username="group-owner", email="owner@example.test")
        successor = User(username="group-successor", email="successor@example.test")
        owner.set_password("test-password")
        successor.set_password("test-password")
        db.session.add_all([owner, successor])
        db.session.flush()
        group = StudyGroup(
            name="Ownership group",
            join_code="OWNERTEST",
            owner_id=owner.id,
        )
        db.session.add(group)
        db.session.flush()
        db.session.add_all([
            StudyGroupMember(group_id=group.id, user_id=owner.id, role="owner"),
            StudyGroupMember(group_id=group.id, user_id=successor.id, role="member"),
        ])
        db.session.commit()
        group_id, owner_id, successor_id = group.id, owner.id, successor.id

    with client.session_transaction() as session:
        session["_user_id"] = str(owner_id)
        session["_fresh"] = True

    detail = client.get(f"/community/{group_id}")
    assert b"Transfer ownership" in detail.data

    response = client.post(
        f"/community/{group_id}/transfer",
        data={"new_owner_id": str(successor_id)},
    )
    assert response.status_code == 302

    with app.app_context():
        group = db.session.get(StudyGroup, group_id)
        assert group.owner_id == successor_id
        assert StudyGroupMember.query.filter_by(
            group_id=group_id, user_id=owner_id
        ).one().role == "member"
        assert StudyGroupMember.query.filter_by(
            group_id=group_id, user_id=successor_id
        ).one().role == "owner"

    response = client.post(f"/community/{group_id}/leave")
    assert response.status_code == 302
    with app.app_context():
        assert StudyGroupMember.query.filter_by(
            group_id=group_id, user_id=owner_id
        ).first() is None
