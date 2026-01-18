FROM python:3.11-slim

WORKDIR /app

COPY ../shared /shared
RUN pip install /shared


COPY api-service/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH=/app
# Copy API app code
COPY api-service/app ./app

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]