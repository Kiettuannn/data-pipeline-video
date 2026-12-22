from pydantic_settings import BaseSettings, SettingsConfigDict

class GatewaySettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    airflow_base_url: str
    airflow_username: str
    airflow_password: str
    etl_api_key: str
    postgres_dsn: str