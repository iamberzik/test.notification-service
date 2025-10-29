import logging
import typing

import faststream
from faststream import rabbit
from faststream.rabbit import message as rabbit_message

from src.libs.rabbitmq import tasks_rabbitmq_settings

base_exception_middleware = faststream.ExceptionMiddleware()


@base_exception_middleware.add_handler(Exception, publish=True)
async def base_exc_handler(
    exc: Exception,
    broker: rabbit.RabbitBroker = faststream.Context(),
    message: rabbit_message.RabbitMessage = faststream.Context(),
    logger: logging.Logger = faststream.Context(),
) -> typing.Any:
    logger.error('Error happened during message processing', exc_info=exc)
    broker_error_message = {
        'message_id': message.message_id,
        'message_body': message.body,
        'exception': str(exc),
    }
    return await broker.publish(broker_error_message, queue=tasks_rabbitmq_settings.exception_queue)
