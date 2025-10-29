import pydantic


class BaseSettings(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(alias_generator=lambda field_name: field_name.upper())


class AppSettings(BaseSettings):
    title: str = pydantic.Field(...)
    show_docs: bool = pydantic.Field(...)
    docs_path: str = pydantic.Field('/docs')
    environment: str = pydantic.Field(...)


class ServerSettings(BaseSettings):
    host: str = pydantic.Field(...)
    port: int = pydantic.Field(...)
