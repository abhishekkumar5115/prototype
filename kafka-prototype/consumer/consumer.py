from kafka import KafkaConsumer, KafkaProducer
import json
import time

MAX_RETRY = 3

consumer = KafkaConsumer(
    "cybersecurity-logs",
    bootstrap_servers='localhost:9092',
    group_id='detection-group',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

def process_event(event):
    if event["action"] == "failed_login":
        raise Exception("Simulated failure")

    print(f"Processed successfully: {event}")


for message in consumer:
    event = message.value

    try:
        process_event(event)

    except Exception as e:
        print(f"Error processing: {event}, Error: {e}")

        retry_count = event.get("retryCount", 0)

        if "userId" not in event:
            print("Sending to DLQ (invalid data)")
            producer.send("cybersecurity-logs-dlq", event)
            continue

        if retry_count < MAX_RETRY:
            event["retryCount"] = retry_count + 1
            print(f"Retrying... count={event['retryCount']}")
            
            producer.send("cybersecurity-logs-retry", event)

        else:
            print("Max retries exceeded → sending to DLQ")
            producer.send("cybersecurity-logs-dlq", event)