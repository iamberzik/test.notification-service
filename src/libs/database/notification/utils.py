from datetime import datetime

from src.libs.database.notification.model import Notification
from src.libs.rabbitmq.tasks.schemas import NotificationType


def save_notification(
    session,
    notification_type: NotificationType,
    message: str,
    destination: str,
    is_failed: bool = False,
) -> Notification:
    try:
        notification = Notification(
            type=notification_type,
            message=message,
            destination=destination,
            is_failed=is_failed,
            sent_at=datetime.now(),
        )

        session.add(notification)
        session.commit()

        print(f"Уведомление сохранено с ID: {notification.id}")
        return notification

    except Exception as e:
        session.rollback()
        print(f"Ошибка при сохранении уведомления: {e}")
        raise
