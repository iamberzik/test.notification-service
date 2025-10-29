import logging

from src.config import settings
from src.libs.rabbitmq import schemas

logger = logging.getLogger('rabbitmq_logger')
tasks_rabbitmq_settings = schemas.RabbitMQSettings.model_validate(settings.RABBITMQ.TASKS)
