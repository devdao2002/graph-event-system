from app.services.sqs_service import SQSService
import uuid

class TaskService:

    def __init__(self):
        self.sqs = SQSService()

    def create_task(self, task_data):
        task_id = str(uuid.uuid4())

        event_payload = {
            "id": task_id,
            "title": task_data.title,
            "depends_on": task_data.depends_on
        }

        self.sqs.send_task_event(event_payload)
        print("event_payload {event_payload}") 
        return {"task_id": task_id, "status": "queued"}