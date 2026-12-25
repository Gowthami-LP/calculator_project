# syntax=docker/dockerfile:1

# ============================================================
# BUILDER STAGE
# ============================================================
FROM python:3.13-alpine AS builder

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONDONTWRITEBYTECODE=1

WORKDIR /build

# Apply Alpine security updates and upgrade pip.
RUN apk upgrade --no-cache \
    && python -m pip install --no-cache-dir --upgrade "pip==26.3.1"

# Install App1 dependencies.
COPY app1/requirements.txt ./requirements.txt

RUN python -m pip install --no-cache-dir --prefix=/install \
    -r requirements.txt

# Install the shared calculator package.
COPY pyproject.toml ./
COPY calculator/ ./calculator/

# Install the shared package and upgrade Python dependencies.
RUN python -m pip install --no-cache-dir --prefix=/install . \
    && python -m pip install --no-cache-dir --prefix=/install --upgrade \
        "msgpack>=1.2.3" \
        "setuptools>=78.1.1" \
        "urllib3>=2.8.0"

# ============================================================
# RUNTIME STAGE
# ============================================================
FROM python:3.13-alpine AS runtime

# Apply available Alpine security updates.
RUN apk upgrade --no-cache

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# Create a non-root application user.
RUN addgroup -S -g 10001 appgroup \
    && adduser -S -D -H -u 10001 -G appgroup appuser

# Copy installed application dependencies.
COPY --from=builder /install /usr/local

# Verify installed packages and remove pip from runtime.
# Pip is only required during the build process.
RUN python -c "import setuptools, msgpack, urllib3; print('setuptools:', setuptools.__version__); print('msgpack:', msgpack.__version__); print('urllib3:', urllib3.__version__)" \
    && python -m pip uninstall -y pip

# Copy only the required App1 source files.
COPY --chown=10001:10001 app1/__init__.py app1/db.py app1/main.py ./app1/

# Run as non-root user.
USER 10001:10001

EXPOSE 8001

# Application health check.
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8001/health', timeout=3)"]

# Start App1.
CMD ["python", "-m", "uvicorn", "app1.main:app", "--host", "0.0.0.0", "--port", "8001"]
