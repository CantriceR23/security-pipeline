# Brings in APIRouter - like a mini FastAPI app for just these routes
from fastapi import APIRouter
from models.model import SecurityLog
# Import our S3 service
from services.s3_service import save_raw_log
from services.kafka_service import send_to_kafka

router = APIRouter()

@router.get("/")
def health_check():
    return {"status": "pipeline is running"}

@router.post("/ingest")

def ingest_log(log: SecurityLog):
    
    log_data =log.model_dump()
    
    filename = save_raw_log(log_data)
    
    # Send to Kinesis stream first - real time streaming
    kafka_response = send_to_kafka(log_data)
    

    return {
        "status": "received",
        "event_id": log.event_id,
        "message": f"Log received from {log.source_ip}",
        "saved_to_s3": filename,
        "kafka_topic":kafka_response['topic'],
        "kafka_partition": kafka_response['partition'],
        "kafka_offset": kafka_response['offset']
    }