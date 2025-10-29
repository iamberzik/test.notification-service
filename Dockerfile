ARG UV_VERSION=ghcr.io/astral-sh/uv:python3.12-alpine
ARG APP_HOME=/notification_service

FROM ${UV_VERSION} AS base
ARG APP_HOME
WORKDIR ${APP_HOME}

ENV \
  UV_COMPILE_BYTECODE=1 \
  UV_LINK_MODE=copy \
  UV_PYTHON_DOWNLOADS=0 \
  PYTHONUNBUFFERED=1 \
  PYTHONDONTWRITEBYTECODE=1

RUN apk add --no-cache curl

FROM base AS builder
COPY pyproject.toml uv.lock ./

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen

FROM base AS release
COPY --from=builder ${APP_HOME} ${APP_HOME}
COPY . .

CMD ["uv", "run", "--no-sync", "main.py"]
