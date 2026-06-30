from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    profile_path = "path"

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int = 5432
    DB_NAME: str
    DRIVER: str = "postgresql+asyncpg"

    @property
    def get_db_url(self):
        return (
            f"{self.DRIVER}://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.DB_NAME}"
        )


settings = Settings()

def get_settings() -> Settings:
    return settings