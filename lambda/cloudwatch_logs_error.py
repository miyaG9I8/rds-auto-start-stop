import os
import json
import gzip
import base64
import boto3

sns = boto3.client("sns")
SNS_TOPIC_ARN = os.environ["SNS_TOPIC_ARN"]
KEYWORD = os.environ.get("KEYWORD", "ERROR")

def lambda_handler(event, context):
    compressed_data = base64.b64decode(event["awslogs"]["data"])
    decompressed_data = gzip.decompress(compressed_data)
    log_data = json.loads(decompressed_data)

    log_group = log_data.get("logGroup")
    log_stream = log_data.get("logStream")
    log_events = log_data.get("logEvents", [])

    # TODO: CloudWatchLogsからERROR の抽出と SNS 通知
    print(f"Received logs from {log_group} / {log_stream}, events={len(log_events)}")
