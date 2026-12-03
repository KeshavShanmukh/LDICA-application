from __future__ import annotations

import pytest

from scripts import validate_project


@pytest.mark.parametrize("relative_path", [
    "app/nested/module.py",
    "scripts/generator/nested.py",
    "tests/nested/test_module.py",
])
def test_check_python_files_rejects_syntax_errors_in_nested_files(
    monkeypatch: pytest.MonkeyPatch, tmp_path, relative_path: str
) -> None:
    app = tmp_path / "app"
    (app / "nested").mkdir(parents=True)
    target = tmp_path / relative_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("def broken(:\n", encoding="utf-8")
    monkeypatch.setattr(validate_project, "APP", app)
    monkeypatch.setattr(validate_project, "ROOT", tmp_path)

    with pytest.raises(SyntaxError):
        validate_project.check_python_files()
