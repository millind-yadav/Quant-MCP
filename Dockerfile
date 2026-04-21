# Note: you must run `uv lock` locally before the first Docker build
FROM ghcr.io/astral-sh/uv:python3.12-bookworm-slim as builder
WORKDIR /app

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-install-project --no-dev

COPY . .
RUN uv sync --frozen --no-dev

FROM python:3.12-slim-bookworm as production
WORKDIR /app

COPY --from=builder /app/.venv /app/.venv
ENV PATH="/app/.venv/bin:$PATH"

# Copy only runtime source
COPY ./src ./src

RUN useradd -m appuser && chown -R appuser:appuser /app
USER appuser

EXPOSE 8000
CMD ["uvicorn", "quant_mcp.server:app", "--host", "0.0.0.0", "--port", "8000"]
