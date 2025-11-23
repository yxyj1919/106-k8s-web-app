# Web application Dockerfile (Flask + Gunicorn)
FROM python:3.11-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install build deps for psycopg2
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# Default port
ENV PORT=8001

# Pod name will be injected via env in Deployment
ENV POD_NAME=""

CMD ["gunicorn", "app.main:create_app()", "-b", "0.0.0.0:8001", "-w", "2"]