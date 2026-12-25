# syntax=docker/dockerfile:1

# Build dependencies and install the shared calculator package.
FROM python:3.13-slim AS builder

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /build

COPY app4/requirements.txt ./requirements.txt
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

RUN addgroup --system appgroup \
    && adduser --system --ingroup appgroup appuser

COPY --from=builder /install /usr/local
COPY --chown=appuser:appgroup app4/__init__.py app4/db.py app4/main.py ./app4/

USER appuser

EXPOSE 8004

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8004/health', timeout=3)" || exit 1

CMD ["python", "-m", "uvicorn", "app4.main:app", "--host", "0.0.0.0", "--port", "8004"]
