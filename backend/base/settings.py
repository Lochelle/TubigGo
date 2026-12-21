from pydantic import BaseModel, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')
    DEBUG: bool

    LOCAL_HOST: str
    DOMAIN:  str

    DEV_MONGO_URI: str
    DB_NAME: str

settings = Settings()

SECRET_KEY="$THISIS@AVERY@SECRET@KEY2026$"
ALG= "HS256"
