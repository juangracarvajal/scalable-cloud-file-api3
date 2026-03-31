from app.authentication.domain.persistences.exceptions import TokenNotFound
from app.authentication.domain.persistences.token_interface import TokenPersistenceInterface
from app.config import redis_settings
from redis import Redis
import uuid

class TokenRedisPersistenceService(TokenPersistenceInterface):
        def __init__(self):
                self.redis_client = Redis(
                        host= redis_settings.host,
                        port= redis_settings.port,
                        decode_responses= True
                )

        def generate_token(self, email: str) -> str:
                random_id = str(uuid.uuid4())
                while self.redis_client.exists(email):
                        random_id = str(uuid.uuid4())
                self.redis_client.set(email, random_id)
                return random_id


        def get_email(self, token: str) -> str:
                if not self.redis_client.exists(token):
                        raise TokenNotFound
                return 


        def delete_token(self, token: str):
                pass