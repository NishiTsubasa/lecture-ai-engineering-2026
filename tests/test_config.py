import os

from app.config import load_env_file


def test_load_env_file_reads_key_without_overriding_shell(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("GEMINI_API_KEY=from-file\n", encoding="utf-8")
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    load_env_file(env_file)

    assert os.environ["GEMINI_API_KEY"] == "from-file"


def test_load_env_file_preserves_existing_shell_value(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("GEMINI_API_KEY=from-file\n", encoding="utf-8")
    monkeypatch.setenv("GEMINI_API_KEY", "from-shell")

    load_env_file(env_file)

    assert os.environ["GEMINI_API_KEY"] == "from-shell"
