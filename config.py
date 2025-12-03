from pydantic_settings import BaseSettings, SettingsConfigDict


class DBConfig(BaseSettings):
    url: str
    # echo: bool
    # echo_pool: bool


class Settings(BaseSettings):
    db_config: DBConfig
    host: str = "http://127.0.0.1:8000"
    hash_salt: str = "kp2008_!"
    token_secret: str = "test"
    ACCESS_TOKEN_MAX_AGE_IN_MINUTES: int = 15
    REFRESH_TOKEN_MAX_AGE_IN_MINUTES: int = 60

    model_config = SettingsConfigDict(
        env_file=(
            ".env.template",
            ".env",
        ),
        env_nested_delimiter="__",
    )


settings = Settings()  # type: ignore
