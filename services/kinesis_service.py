import boto3
import json


session = boto3.Session(profile_name='pipline')

#Connect to kinesis
kinesis_client = session.client(
    'kinesis',
    region_name ='us-east-1'
)

STREAM_NAME = "security-log-stream"

def send_to_stream(log_data: dict):
    # Convert dict to JSON string for Kinesis
    # partition_key determines which shard the record goes to
    # we use source_ip so logs from same IP go to same shard
    response = kinesis_client.put_record(
        StreamName=STREAM_NAME,
        Data=json.dumps(log_data, default=str),
        PartitionKey=log_data.get('source_ip', 'default')
    )
    return{
        "shard_id": response['ShardId'],
        "sequence_number": response['SequenceNumber']
    }