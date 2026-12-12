from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_host: str
    database_port: int
    database_name: str
    database_user: str
    database_password: str

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding="utf-8",
    )

    @property
    def database_url(self) -> str:
        url = "postgresql+psycopg://postgres:password@localhost:5432/atlas_wms"
        return url

settings = Settings()

