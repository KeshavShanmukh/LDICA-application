from app.services.diagnostics import writable_directory_check


def test_writable_directory_check_preserves_existing_probe_named_file(tmp_path):
    marker = tmp_path / ".ldica-write-check"
    marker.write_text("keep existing data", encoding="utf-8")

    result = writable_directory_check(tmp_path)

    assert result["status"] == "ok"
    assert marker.read_text(encoding="utf-8") == "keep existing data"
    assert list(tmp_path.glob(".ldica-write-check-*")) == []
