import sys
import os
import json
import time
import logging
import boto3

# -------------------------------------------------
# Fix import path (monorepo local dev)
# -------------------------------------------------
# BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../backend"))
# sys.path.append(BASE_DIR)
# from app.core.config import 

from config import settings
from graph_service import process_task

# -------------------------------------------------
# Structured Logging (JSON)
# -------------------------------------------------
from pythonjsonlogger import jsonlogger

def setup_logger():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler()
    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger

logger = setup_logger()

# -------------------------------------------------
# Prometheus Metrics
# -------------------------------------------------
from prometheus_client import Counter, Histogram, start_http_server

tasks_processed = Counter(
    "tasks_processed_total",
    "Total successfully processed tasks"
)

tasks_failed = Counter(
    "tasks_failed_total",
    "Total failed tasks"
)

task_duration = Histogram(
    "task_processing_seconds",
    "Time spent processing a task"
)

# -------------------------------------------------
# AWS SQS Client
# -------------------------------------------------
sqs = boto3.client(
    "sqs",
    region_name=settings.AWS_REGION
)

# -------------------------------------------------
# Worker Logic
# -------------------------------------------------
def poll_messages():
    logger.info("Worker started")

    while True:
        response = sqs.receive_message(
            QueueUrl=settings.SQS_QUEUE_URL,
            MaxNumberOfMessages=10,
            WaitTimeSeconds=10
        )

        messages = response.get("Messages", [])

        for msg in messages:
            body = json.loads(msg["Body"])
            task_id = body.get("id")

            logger.info(
                "task_received",
                extra={"task_id": task_id}
            )

            try:
                with task_duration.time():
                    process_task(body)

                tasks_processed.inc()

                sqs.delete_message(
                    QueueUrl=settings.SQS_QUEUE_URL,
                    ReceiptHandle=msg["ReceiptHandle"]
                )

                logger.info(
                    "task_processed",
                    extra={"task_id": task_id, "status": "success"}
                )

            except Exception as e:
                tasks_failed.inc()

                logger.exception(
                    "task_failed",
                    extra={"task_id": task_id, "error": str(e)}
                )
                # IMPORTANT:
                # Do NOT delete message
                # SQS will retry
                # After maxReceiveCount -> goes to DLQ

        time.sleep(2)


# -------------------------------------------------
# Entry Point
# -------------------------------------------------
if __name__ == "__main__":
    # Expose Prometheus metrics on port 8001
    start_http_server(8001)
    logger.info("Metrics server started on port 8001")

    poll_messages()