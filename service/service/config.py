from pydantic_settings import BaseSettings


class Config(BaseSettings):
    DEBUG: bool = False
    SECRET_KEY: str = 'django-insecure-tvvk7mlta#c=0bb!ced=d_03@p903wy4zhacve3r3pkidr2lnn'
    REDIS_HOST: str = 'localhost'
    REDIS_PORT: int = 6379

    DB_NAME: str = 'postgres'
    DB_USER: str = 'postgres'
    DB_PWD: str = 'postgres'
    DB_HOST: str = 'localhost'
    DB_PORT: int = 5432

    @property
    def REDIS_URL(self) -> str:
        return f'redis://{self.REDIS_HOST}:{self.REDIS_PORT}/0'


CONFIG = Config()
