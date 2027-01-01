from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import SecretStr, Field
from dotenv import load_dotenv

class Settings(BaseSettings):
    model_config = SettingsConfigDict(hide_input_in_errors=True)
    openai_api_key: SecretStr = Field(min_length=1)
    chat_model: str = "gpt-6-luna"
    embedding_model: str = "text-embedding-3-small"

def get_settings() -> Settings:
    load_dotenv(".env")
    return Settings() # pyright: ignore[reportCallIssue]