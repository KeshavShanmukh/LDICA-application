from app import load_user


def test_load_user_returns_none_for_invalid_id(app):
    with app.app_context():
        assert load_user("not-an-integer") is None
