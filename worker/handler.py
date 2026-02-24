import json
from graph_service import process_task

def handler(event, context):
    for record in event["Records"]:
        body = json.loads(record["body"])
        process_task(body)