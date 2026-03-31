from pydantic_settings import BaseSettings, SettingsConfigDict


class PostgresSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="PSQL_DB_")

    database: str
    username: str
    password: str
    host: str
    port: str


postgres_settings = PostgresSettings()

DATABASE_URL = "postgres://{}:{}@{}:{}/{}".format(
    postgres_settings.username,
    postgres_settings.password,
    postgres_settings.host,
    postgres_settings.port,
    postgres_settings.database,
)

class MinioSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="MINIO_")
    
    root_user: str
    root_password: str
    host: str
    port: str
    bucket_name: str


minio_settings = MinioSettings()

class RedisSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="REDIS_")
    host: str
    port: str

redis_settings = RedisSettings()

models = ["app.authentication.models", "aerich.models"]