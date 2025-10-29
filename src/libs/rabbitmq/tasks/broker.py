from faststream import rabbit as faststream_rabbitmq
from faststream.rabbit import prometheus as faststream_prometheus
from faststream.rabbit.utils import RabbitClientProperties

from src import config
from src.libs import rabbitmq as libs_rabbitmq, tooling
from src.libs.rabbitmq import exception_handlers, tasks_rabbitmq_settings

tasks_broker = faststream_rabbitmq.RabbitBroker(
    tasks_rabbitmq_settings.url,
    logger=libs_rabbitmq.logger,
    middlewares=[
        faststream_prometheus.RabbitPrometheusMiddleware(registry=tooling.metrics_registry),
        exception_handlers.base_exception_middleware,
    ],
)
