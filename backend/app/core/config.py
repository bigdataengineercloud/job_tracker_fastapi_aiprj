from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    
    app_name: str = "Job Tracker Dev"
    
    # Database details
    postgres_user: str
    postgres_password : str
    postgres_db: str
    postgres_host: str = "localhost"
    postgres_port: int = 5434
    
    @property
    def database_url(self) -> URL:
        url = URL.create(
            drivername="postgresql+asyncpg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db
        )
        return url
    
settings  = Settings()
print(settings.database_url)