FROM python:3.11-slim
WORKDIR /app
COPY Pipfile .
RUN pip install pipenv && pipenv install --system
COPY app ./app
CMD ["python", "app/main.py"]