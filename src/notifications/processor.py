import typing

from src.libs.database.config import Session
from src.libs.database.notification.utils import save_notification
from src.libs.rabbitmq.tasks import schemas

processors: dict[schemas.NotificationType, typing.Any] = {
    schemas.NotificationType.EMAIL: None,
    schemas.NotificationType.TG: None,
    schemas.NotificationType.PHONE: None,
}


def process_notifications(body: schemas.NotificationRequestBody):
    """Метод пытается по очереди отправить уведомления на указанные ресурсы,
    в случае возникновения ошибки переходим к следующему.
    """

    for service in body.services:

        if not (processor := processors.get(service.type, None)):
            raise ValueError(f'No processor found for {service.type}')

        is_failed = True

        try:
            processor.run(service.destination, body.message)
            is_failed = False
        finally:
            with Session() as session:
                save_notification(
                    session=session,
                    notification_type=service.type,
                    message=body.message,
                    destination=service.destination,
                    is_failed=is_failed,
                )

        if is_failed:
            continue
        else:
            break
