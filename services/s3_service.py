import boto3
import json
from datetime import datetime

s3_client = boto3.client('s3')

#Names of the Bucket
RAW_BUCKET = "security-pipeline-raw-2026"
PROCCESSED_BUCKET ="security-pipeline-process-2026"

def save_raw_log(log_data: dict):
    # Convert datetime objects to strings so JSON can handle them
    log_data_serializable = {
        key: str(value) if hasattr(value, 'isoformat') else value
        for key, value in log_data.items()
    }
    filename = f"logs/{datetime.utcnow().strftime('%Y/%m/%d/%H%M%S')}.json"
    
    #Save the log to out raw S3 Bucket
    s3_client.put_object(
        Bucket=RAW_BUCKET,
        Key=filename,
        Body=json.dumps(log_data_serializable),
        ContentType='application/json'
    )
    
    return filename

