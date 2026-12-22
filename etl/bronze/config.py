from pydantic_settings import BaseSettings, SettingsConfigDict


class BronzeSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    minio_endpoint: str
    minio_access_key: str
    minio_secret_key: str
    landing_bucket: str
    bronze_bucket: str
    quarantine_bucket: str
    postgres_dsn: str