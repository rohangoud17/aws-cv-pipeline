import json
import boto3
import uuid
from datetime import datetime

# AWS clients
s3 = boto3.client("s3")
rekognition = boto3.client("rekognition")
dynamodb = boto3.resource("dynamodb")

TABLE_NAME = "cv-pipeline-results"


def lambda_handler(event, context):
    """
    Triggered by S3 upload.
    Phase 1: Logs the event to CloudWatch.
    Phase 2: Runs Rekognition and stores results in DynamoDB.
    """

    # --- Phase 1: Parse S3 event ---
    bucket = event["Records"][0]["s3"]["bucket"]["name"]
    key = event["Records"][0]["s3"]["object"]["key"]

    print(f"[Phase 1] New upload detected — Bucket: {bucket}, Key: {key}")

    # --- Phase 2: Run Rekognition (uncomment after completing Section 23) ---
    # labels = detect_labels(bucket, key)
    # save_results(key, labels)
    # print(f"[Phase 2] Detected {len(labels)} labels for {key}")

    return {
        "statusCode": 200,
        "body": json.dumps({"message": "Pipeline triggered successfully", "key": key})
    }


def detect_labels(bucket, key):
    """Runs Rekognition object detection on the uploaded image."""
    response = rekognition.detect_labels(
        Image={"S3Object": {"Bucket": bucket, "Name": key}},
        MaxLabels=10,
        MinConfidence=75
    )
    return response["Labels"]


def save_results(image_key, labels):
    """Saves detection results to DynamoDB."""
    table = dynamodb.Table(TABLE_NAME)
    table.put_item(
        Item={
            "id": str(uuid.uuid4()),
            "image_key": image_key,
            "timestamp": datetime.utcnow().isoformat(),
            "labels": [
                {"name": label["Name"], "confidence": str(label["Confidence"])}
                for label in labels
            ]
        }
    )