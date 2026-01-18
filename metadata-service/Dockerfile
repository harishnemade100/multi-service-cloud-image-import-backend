FROM python:3.11-slim
WORKDIR /app

COPY shared /shared
RUN pip install /shared

COPY metadata-service/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY metadata-service/app ./app

ENV PYTHONPATH=/app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]