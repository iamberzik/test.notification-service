import pydantic

from src.config import schemas


class DatabaseSettings(schemas.BaseSettings):
    engine: str = pydantic.Field('postgresql+asyncpg')
    sync_engine: str = pydantic.Field('postgresql')
    host: str = pydantic.Field('localhost')
    port: int = pydantic.Field(5432)
    db: str = pydantic.Field(...)
    username: str = pydantic.Field(...)
    password: str = pydantic.Field(...)

    @property
    def _url(self) -> str:
        return f'{self.username}:{self.password}@{self.host}:{self.port}/{self.db}'

    @property
    def async_url(self) -> str:  # noqa: D102
        return f'{self.engine}://{self._url}'

    @property
    def sync_url(self) -> str:  # noqa: D102
        return f'{self.sync_engine}://{self._url}'
