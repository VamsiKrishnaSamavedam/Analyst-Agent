FROM python:3.12-slim

WORKDIR /app
# psycopg2 may require compilation on Linux.
RUN apt-get update && apt-get install -y --no-install-recommends build-essential libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock README.md LICENSE ./
COPY src ./src
COPY agents ./agents
COPY models ./models
COPY utils ./utils
# Editable installation keeps the application's source-relative data path in /app.
RUN pip install --no-cache-dir -e .

RUN useradd --create-home appuser && mkdir -p /app/data/runtime && chown -R appuser:appuser /app
USER appuser
EXPOSE 8000
CMD ["uvicorn", "ai_agent.api:app", "--host", "0.0.0.0", "--port", "8000"]
