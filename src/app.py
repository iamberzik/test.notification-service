from faststream import asgi as faststream_asgi

from src import api, config
from src.libs.rabbitmq.tasks import broker


app = faststream_asgi.AsgiFastStream(
    broker.tasks_broker,
    asgi_routes=api.asgi_routes,  # type:ignore[arg-type]
    asyncapi_path=config.app_settings.docs_path if config.app_settings.show_docs else None,
)
