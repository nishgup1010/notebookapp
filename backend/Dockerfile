FROM python:3.11-slim

RUN adduser --disabled-password --gecos "" --uid 1001 appuser || true
WORKDIR /app

COPY ./app /app/app
COPY requirements.txt /app/requirements.txt

RUN pip install --no-cache-dir -r /app/requirements.txt

USER 1001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
