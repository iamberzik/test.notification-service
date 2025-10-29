import enum

import pydantic


class NotificationType(enum.StrEnum):
    EMAIL = 'email'
    TG = 'tg'
    PHONE = 'phone'


class NotificationExternalServiceConfig(pydantic.BaseModel):
    type: NotificationType = pydantic.Field(..., description='Тип внешнего сервиса для отправки')
    destination: str = pydantic.Field(
        ..., description='Идентификатор для отправки уведомления (telegram id, email, номер телефона',
    )


class NotificationRequestBody(pydantic.BaseModel):
    request_id: str | None = pydantic.Field(None, description='Request ID для сквозного исследования логов')
    configs: list[NotificationExternalServiceConfig] = pydantic.Field(
        ..., description='Список конфигураций для отправки уведомлений, приоритетность определяется исходным порядком',
    )
    message: str = pydantic.Field(..., description='Текст уведомления')
