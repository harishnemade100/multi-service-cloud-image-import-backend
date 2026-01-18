FROM python:3.11-slim
WORKDIR /app


COPY shared /shared
RUN pip install /shared



COPY worker-service/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY worker-service/app ./app

ENV PYTHONPATH=/app

CMD ["python", "-m", "app.main"]