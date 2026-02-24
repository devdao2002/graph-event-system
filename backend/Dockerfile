FROM python:3.14-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    boto3 \
    neo4j

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]