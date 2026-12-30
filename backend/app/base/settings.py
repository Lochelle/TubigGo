from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        env_file_encoding='utf-8'
    )
    DEBUG: bool
    LOCAL_HOST: str
    DOMAIN:  str
    DEV_MONGO_URI: str
    DB_NAME: str

    SECRET_KEY: str
    ALG: str

    UPSTASH_REDIS_REST_URL_TCP: str
    UPSTASH_REDIS_REST_TOKEN: str


settings = Settings()
