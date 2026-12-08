# syntax=docker/dockerfile:1
FROM python:3.14.10-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    MPLCONFIGDIR=/tmp/matplotlib \
    YOLO_AUTOINSTALL=false \
    YOLO_OFFLINE=true \
    YOLO_CONFIG_DIR=/app/data/runtime

WORKDIR /app

# OpenCV's wheel needs these shared libraries even without desktop windows.
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgl1 libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-cpu.lock ./
RUN --mount=type=cache,target=/root/.cache/pip \
    python -m pip install --only-binary=:all: -r requirements-cpu.lock

COPY pyproject.toml ./
COPY src/ ./src/
RUN python -m pip install --no-deps --no-build-isolation . \
    && useradd --create-home --uid 10001 bordershield \
    && mkdir -p /app/data /app/models /app/videos \
    && chown -R bordershield:bordershield /app/data
COPY config/ ./config/
COPY .streamlit/ ./.streamlit/

USER bordershield
EXPOSE 8501
HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8501/_stcore/health', timeout=3)"
CMD ["python", "-m", "streamlit", "run", "src/bordershield/app.py", "--server.address=0.0.0.0", "--server.port=8501"]
