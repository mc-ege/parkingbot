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
