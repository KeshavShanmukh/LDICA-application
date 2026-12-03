import sqlite3
import sys

from scripts import backup_database


def _configure_backup(monkeypatch, source, destination):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{source.as_posix()}")
    monkeypatch.setattr(sys, "argv", ["backup_database.py", str(destination)])


def test_failed_backup_preserves_existing_destination(tmp_path, monkeypatch, capsys):
    source = tmp_path / "corrupt.sqlite"
    source.write_bytes(b"not a SQLite database")
    destination = tmp_path / "previous-backup.sqlite"
    original_contents = b"existing backup must survive"
    destination.write_bytes(original_contents)
    _configure_backup(monkeypatch, source, destination)

    result = backup_database.main()

    assert result == 1
    assert destination.read_bytes() == original_contents
    assert list(tmp_path.glob(f".{destination.name}.*.tmp")) == []
    assert "Backup failed:" in capsys.readouterr().err


def test_successful_backup_replaces_destination_with_verified_copy(tmp_path, monkeypatch):
    source = tmp_path / "source.sqlite"
    with sqlite3.connect(source) as connection:
        connection.execute("CREATE TABLE sample (value TEXT)")
        connection.execute("INSERT INTO sample VALUES ('verified')")
    destination = tmp_path / "backup.sqlite"
    destination.write_bytes(b"previous backup")
    _configure_backup(monkeypatch, source, destination)

    result = backup_database.main()

    assert result == 0
    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT value FROM sample").fetchone() == ("verified",)
        assert connection.execute("PRAGMA integrity_check").fetchone() == ("ok",)
