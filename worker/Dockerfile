FROM python:3.14-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir \
    boto3 \
    prometheus_client \
    python-json-logger \
    neo4j

CMD ["python", "local_consumer.py"]