import pytest
from pydantic import ValidationError
from parkingbot.config import get_settings

def test_missing_api_key_is_rejected(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("OPENAI_API_KEY", raising = False)
    with pytest.raises(ValidationError):
        get_settings()

def test_empty_api_key_is_rejected(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("OPENAI_API_KEY", "")
    with pytest.raises(ValidationError):
        get_settings()

def test_api_key_is_hidden_when_printed(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("OPENAI_API_KEY", "fake-key")

    settings = get_settings()

    assert settings.openai_api_key.get_secret_value() == "fake-key"
    assert "fake-key" not in str(settings)

def test_extra_names_in_env_file_are_ignored(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    for name in ["OPENAI_API_KEY", "LANGSMITH_API_KEY"]:
        monkeypatch.setenv(name, "temp")
        monkeypatch.delenv(name)

    (tmp_path / ".env").write_text("OPENAI_API_KEY=fake-openai-key\nLANGSMITH_API_KEY=abc\n")

    settings = get_settings()
    assert settings.openai_api_key.get_secret_value() == "fake-openai-key"
