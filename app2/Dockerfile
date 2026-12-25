
# syntax=docker/dockerfile:1

# Build dependencies and install the shared calculator package.
FROM python:3.13-slim AS builder

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /build

COPY app2/requirements.txt ./requirements.txt

RUN python -m pip install --no-cache-dir --prefix=/install -r requirements.txt

COPY pyproject.toml ./
COPY calculator/ ./calculator/

RUN python -m pip install --no-cache-dir --prefix=/install .

# Minimal runtime image.
FROM python:3.13-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Create a non-root user with fixed numeric UID and GID.
RUN addgroup --system --gid 10001 appgroup \
    && adduser --system --uid 10001 --ingroup appgroup appuser

# Copy installed dependencies and application source.
COPY --from=builder /install /usr/local

COPY --chown=10001:10001 app2/__init__.py app2/db.py app2/main.py ./app2/

# Run as a non-root user.
USER 10001:10001

EXPOSE 8002

# Container health check.
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8002/health', timeout=3)"]

# Start FastAPI application.
CMD ["python", "-m", "uvicorn", "app2.main:app", "--host", "0.0.0.0", "--port", "8002"]
