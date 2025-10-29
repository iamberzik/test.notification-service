from src.libs import rabbitmq as libs_rabbitmq
from src.libs.rabbitmq.tasks import broker as libs_rabbitmq_broker, schemas
from src.notifications.processor import process_notifications


@libs_rabbitmq_broker.tasks_broker.subscriber(
    libs_rabbitmq.tasks_rabbitmq_settings.queue,
    title='ProcessNotificationRequest',
    description=(
            'Отправляет уведомления согласно приоритету переданному в теле запроса'
    ),
)
async def process_notification_request(body: schemas.NotificationRequestBody) -> None:
    process_notifications(body)
