import sqlite3
import sys

from scripts import backup_database


def _configure_backup(tmp_path, monkeypatch, source, destination):
    instance = tmp_path / "instance"
    instance.mkdir()
    source_path = instance / source
    monkeypatch.setattr(backup_database, "ROOT", tmp_path)
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{source}")
    monkeypatch.setattr(sys, "argv", ["backup_database.py", str(destination)])
    return source_path


def test_failed_backup_preserves_existing_destination(tmp_path, monkeypatch, capsys):
    destination = tmp_path / "backup.sqlite"
    destination.write_bytes(b"existing backup")
    source = _configure_backup(tmp_path, monkeypatch, "broken.sqlite", destination)
    source.write_bytes(b"not a sqlite database")

    assert backup_database.main() == 1

    assert destination.read_bytes() == b"existing backup"
    assert not list(tmp_path.glob(".backup.sqlite.*.tmp"))
    assert "Backup failed:" in capsys.readouterr().err


def test_successful_backup_atomically_replaces_destination(tmp_path, monkeypatch):
    destination = tmp_path / "backup.sqlite"
    destination.write_bytes(b"old backup")
    source = _configure_backup(tmp_path, monkeypatch, "source.sqlite", destination)
    with sqlite3.connect(source) as connection:
        connection.execute("CREATE TABLE sample (value TEXT)")
        connection.execute("INSERT INTO sample VALUES ('verified')")

    assert backup_database.main() == 0

    with sqlite3.connect(destination) as connection:
        assert connection.execute("SELECT value FROM sample").fetchone() == ("verified",)
    assert not list(tmp_path.glob(".backup.sqlite.*.tmp"))
