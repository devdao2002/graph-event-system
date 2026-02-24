import boto3
from app.core.config import settings

class S3Service:

    def __init__(self):
        self.client = boto3.client(
            "s3",
            region_name=settings.AWS_REGION
        )

    def generate_presigned_upload_url(self, key: str):
        return self.client.generate_presigned_url(
            "put_object",
            Params={
                "Bucket": settings.S3_BUCKET,
                "Key": key
            },
            ExpiresIn=3600
        )