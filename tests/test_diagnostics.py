from app.services.diagnostics import writable_directory_check


def test_writable_directory_check_preserves_existing_probe_named_file(tmp_path):
    existing_file = tmp_path / ".ldica-write-check"
    existing_file.write_text("keep this file", encoding="utf-8")

    result = writable_directory_check(tmp_path)

    assert result["status"] == "ok"
    assert existing_file.read_text(encoding="utf-8") == "keep this file"
    assert sorted(path.name for path in tmp_path.iterdir()) == [".ldica-write-check"]


def test_writable_directory_check_fails_when_path_is_a_file(tmp_path):
    target = tmp_path / "not-a-directory"
    target.write_text("not a directory", encoding="utf-8")

    result = writable_directory_check(target)

    assert result == {
        "name": "instance_directory",
        "status": "fail",
        "detail": "directory is not writable",
    }
