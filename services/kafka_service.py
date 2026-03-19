from kafka import KafkaProducer, KafkaConsumer
import json
import os


# Producer - sends message to Kafka"
# Before sending any message to Kafka automatically convert 
# it from a Python dictionary to a JSON string to bytes."
def get_producer():
    return KafkaProducer(
        bootstrap_servers= os.environ.get('KAFKA_BOOTSTRAP_SERVERS'),
        value_serializer=lambda v: json.dumps(v, default=str).encode('utf-8')
    )


# Name of topic - like a kinesis stream name
TOPIC = "security-logs"

def send_to_kafka(log_data: dict):
    #Send log to Kafka topic
    producer = get_producer()
    future = producer.send(TOPIC, value=log_data)
    result = future.get(timeout=10)
    
    return{
        "topic": TOPIC,
        "partition":result.partition,
        "offset": result.offset
    }

def consumer_from_kafka():
    #Read message From Kafka
    consumer = KafkaConsumer(
        TOPIC,
        bootstrap_servers= os.environ.get('KAFKA_BOOTSTRAP_SERVERS'),
        auto_offset_reset='earliest',
        value_deserializer=lambda m: json.loads(m.decode('utf-8'))
    )
    
    messages = []
    for message in consumer:
        messages.append(message)
        if len(messages) >= 10:
            break
    return messages
        
        