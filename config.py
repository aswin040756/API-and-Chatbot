from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    app_name: str = "Chat and Student API"
    cors_origins: str = "http://localhost:3000,http://127.0.0.1:5500"
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )
    @property
    def cors_origins_list(self):
        return [
            origin.strip()
            for origin in self.cors_origins.split(",")
            if origin.strip()
        ]
settings = Settings()