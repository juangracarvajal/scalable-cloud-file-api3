
from app.authentication.persistence.redis.token import TokenRedisPersistenceService
from dependency_injector import containers, providers

class TokenPersistences(containers.DeclarativeContainer):
    redis = providers.Singleton(
        TokenRedisPersistenceService
    )