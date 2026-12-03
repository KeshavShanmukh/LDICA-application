import pytest

from scripts import validate_project


def test_python_syntax_scan_includes_curriculum_catalogs(tmp_path, monkeypatch):
    root = tmp_path
    app = root / "app"
    catalogs = root / "curriculum_catalogs"
    app.mkdir()
    catalogs.mkdir()
    (catalogs / "broken_catalog.py").write_text("def broken(:\n", encoding="utf-8")

    monkeypatch.setattr(validate_project, "ROOT", root)
    monkeypatch.setattr(validate_project, "APP", app)

    with pytest.raises(SyntaxError, match="invalid syntax"):
        validate_project.check_python_files()
