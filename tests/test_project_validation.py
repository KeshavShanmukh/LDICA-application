from pathlib import Path

from scripts.validate_project import check_python_files


def test_python_syntax_check_includes_root_entry_point():
    root = Path(__file__).resolve().parents[1]
    assert root / "app.py" in check_python_files()
