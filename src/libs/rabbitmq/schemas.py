import pydantic

from src.config import schemas


class RabbitMQBaseSettings(schemas.BaseSettings):
    user: str = pydantic.Field(...)
    password: str = pydantic.Field(...)
    host: str = pydantic.Field(...)
    port: int = pydantic.Field(..., gt=0)
    vhost: str = pydantic.Field(...)

    @property
    def url(self) -> str:  # noqa: D102
        return f'amqp://{self.user}:{self.password}@{self.host}:{self.port}{self.vhost}'


class RabbitMQSettings(RabbitMQBaseSettings):
    queue: str = pydantic.Field(...)
    exception_queue: str = pydantic.Field(...)
