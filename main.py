import uvicorn  # noqa: E402

from src.app import app  # noqa: E402
from src.config import server_settings  # noqa: E402

uvicorn_config = uvicorn.Config(
    app=app,
    host=server_settings.host,
    port=server_settings.port,
)
server = uvicorn.Server(uvicorn_config)

if __name__ == '__main__':
    import asyncio

    asyncio.run(server.serve())
