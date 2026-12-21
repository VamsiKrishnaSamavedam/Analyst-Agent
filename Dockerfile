FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.13.9 /uv /uvx /bin/
WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never \
    UV_NO_CACHE=1 \
    PATH="/app/.venv/bin:$PATH"

# psycopg2 may require compilation on Linux.
RUN apt-get update && apt-get install -y --no-install-recommends build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock README.md LICENSE .python-version ./
COPY src ./src
COPY agents ./agents
COPY models ./models
COPY utils ./utils
# Locked, editable installation keeps the application's data path in /app.
RUN uv sync --locked --no-dev

RUN useradd --create-home appuser && mkdir -p /app/data/runtime && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
CMD ["uvicorn", "ai_agent.api:app", "--host", "0.0.0.0", "--port", "8000"]
