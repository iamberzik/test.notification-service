from prometheus_client import make_asgi_app

from src.libs.tooling.metrics import metrics_registry

asgi_routes = [
    ('/metrics', make_asgi_app(metrics_registry)),
]
