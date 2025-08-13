from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
	# App
	app_name: str = Field(default="LinguaLoop API")
	api_prefix: str = Field(default="/api/v1")
	debug: bool = Field(default=True)

	# Security
	jwt_secret_key: str = Field(default="change-me")
	jwt_algorithm: str = Field(default="HS256")
	access_token_expire_minutes: int = Field(default=60 * 24)

	# DB (dev default: sqlite)
	database_url: str = Field(default="sqlite+aiosqlite:///./dev.db")

	class Config:
		env_file = ".env"
		case_sensitive = False


def get_settings() -> Settings:
	return Settings()  # type: ignore
