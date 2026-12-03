"""Read-only diagnostics helpers shared by CLI checks and tests."""
import tempfile
from pathlib import Path
from sqlalchemy import text


def database_check(engine):
    """Return a minimal database status without exposing connection credentials."""
    try:
        with engine.connect() as connection:
            dialect = engine.dialect.name
            if dialect == "sqlite":
                result = connection.execute(text("PRAGMA integrity_check")).scalar()
                if result != "ok":
                    return {"name": "database", "status": "fail", "detail": "integrity check failed"}
            else:
                connection.execute(text("SELECT 1")).scalar()
        return {"name": "database", "status": "ok", "detail": f"{dialect} connection and basic check succeeded"}
    except Exception:
        # Never return connection strings or exception text; these can contain secrets.
        return {"name": "database", "status": "fail", "detail": "connection or integrity check failed"}


def writable_directory_check(path):
    target = Path(path)
    probe_path = None
    try:
        target.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix=".ldica-write-check-",
            dir=target,
            delete=False,
        ) as probe:
            probe_path = Path(probe.name)
            probe.write("ok")
        probe_path.unlink()
        return {"name": "instance_directory", "status": "ok", "detail": "directory is writable"}
    except OSError:
        if probe_path is not None:
            try:
                probe_path.unlink(missing_ok=True)
            except OSError:
                pass
        return {"name": "instance_directory", "status": "fail", "detail": "directory is not writable"}
