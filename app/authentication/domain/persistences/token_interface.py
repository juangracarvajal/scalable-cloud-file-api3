from abc import ABC, abstractmethod

class TokenPersistenceInterface(ABC):
    @abstractmethod
    def generate_token(self, email: str) -> str:
        pass

    @abstractmethod
    def get_email(self, token: str) -> str:
        pass

    @abstractmethod
    def delete_token(self, token: str):
        pass