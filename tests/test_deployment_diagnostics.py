from scripts import check_deployment


def _stub_dependency_checks(monkeypatch):
    monkeypatch.setattr(
        check_deployment,
        "database_check",
        lambda engine: {"name": "database", "status": "ok", "detail": "available"},
    )
    monkeypatch.setattr(
        check_deployment,
        "writable_directory_check",
        lambda path: {"name": "instance_directory", "status": "ok", "detail": "writable"},
    )


def test_run_checks_passes_with_secure_deployment_configuration(app, monkeypatch):
    _stub_dependency_checks(monkeypatch)
    app.config.update(SECRET_KEY="s" * 32, SESSION_COOKIE_SECURE=True)

    with app.app_context():
        results = check_deployment.run_checks(app)

    assert {result["name"]: result["status"] for result in results} == {
        "database": "ok",
        "instance_directory": "ok",
        "session_secret": "ok",
        "https_cookie": "ok",
    }


def test_run_checks_flags_weak_secret_and_insecure_cookie(app, monkeypatch):
    _stub_dependency_checks(monkeypatch)
    app.config.update(SECRET_KEY="short", SESSION_COOKIE_SECURE=False)

    with app.app_context():
        results = check_deployment.run_checks(app)

    assert {result["name"]: result["status"] for result in results} == {
        "database": "ok",
        "instance_directory": "ok",
        "session_secret": "fail",
        "https_cookie": "warning",
    }
