from app.services.diagnostics import writable_directory_check


def test_writable_directory_check_preserves_existing_probe_named_file(tmp_path):
    existing_probe = tmp_path / ".ldica-write-check"
    existing_probe.write_text("keep me", encoding="utf-8")

    result = writable_directory_check(tmp_path)

    assert result["status"] == "ok"
    assert existing_probe.read_text(encoding="utf-8") == "keep me"
    assert list(tmp_path.iterdir()) == [existing_probe]
