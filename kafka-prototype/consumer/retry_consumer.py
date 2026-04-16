from kafka import KafkaConsumer, KafkaProducer
import json
import time

consumer = KafkaConsumer(
    "cybersecurity-logs-retry",
    bootstrap_servers='localhost:9092',
    group_id='retry-group',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

for message in consumer:
    event = message.value

    print(f"Retrying event after delay: {event}")

    time.sleep(5)  # backoff

    producer.send("cybersecurity-logs", event)