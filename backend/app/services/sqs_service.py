import boto3
import json
from app.core.config import settings

class SQSService:

    def __init__(self):
        self.client = boto3.client(
            "sqs",
            region_name=settings.AWS_REGION
        )

    def send_task_event(self, payload: dict):
        response = self.client.send_message(
            QueueUrl=settings.SQS_QUEUE_URL,
            MessageBody=json.dumps(payload)
        )
        return response