from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "{{PROJECT_NAME}}"
    debug: bool = False

    model_config = {"env_file": ".env"}


settings = Settings()
