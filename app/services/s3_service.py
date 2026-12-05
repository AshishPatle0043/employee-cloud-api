
import os
import uuid

import boto3

from pathlib import Path
from dotenv import load_dotenv
from fastapi import HTTPException, UploadFile
from botocore.exceptions import (
    ClientError,
    BotoCoreError
)

load_dotenv()

AWS_REGION = os.getenv(
    "AWS_REGION",
    "ap-south-1"
)

AWS_S3_BUCKET = os.getenv(
    "AWS_S3_BUCKET"
)

MAX_FILE_SIZE = 5 * 1024 * 1024

ALLOWED_TYPES = {
    "application/pdf": ".pdf",
    "image/jpeg": ".jpg",
    "image/png": ".png"
}


def get_s3_client():

    if not AWS_S3_BUCKET:
        raise HTTPException(
            status_code=503,
            detail="AWS S3 bucket is not configured"
        )

    return boto3.client(
        "s3",
        region_name=AWS_REGION
    )


def upload_document(
    file: UploadFile,
    employee_id: int
):

    if file.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, JPG and PNG files are allowed"
        )

    file.file.seek(0, 2)
    file_size = file.file.tell()
    file.file.seek(0)

    if file_size > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 5 MB"
        )

    extension = ALLOWED_TYPES[file.content_type]

    file_key = (
        f"employees/{employee_id}/"
        f"{uuid.uuid4().hex}{extension}"
    )

    try:

        s3 = get_s3_client()

        s3.upload_fileobj(
            file.file,
            AWS_S3_BUCKET,
            file_key,
            ExtraArgs={
                "ContentType": file.content_type,
                "ServerSideEncryption": "AES256"
            }
        )

        return file_key

    except (ClientError, BotoCoreError):
        raise HTTPException(
            status_code=502,
            detail="AWS S3 upload failed"
        )


def generate_document_url(file_key: str):

    try:

        s3 = get_s3_client()

        return s3.generate_presigned_url(
            "get_object",
            Params={
                "Bucket": AWS_S3_BUCKET,
                "Key": file_key
            },
            ExpiresIn=300
        )

    except (ClientError, BotoCoreError):
        raise HTTPException(
            status_code=502,
            detail="Unable to generate download URL"
        )
