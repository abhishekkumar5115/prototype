from kafka import KafkaProducer
import json
import time
import random
import uuid

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    key_serializer=lambda k: k.encode(),
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

users = ["U1","U2","U3"]

while True:
    user_id = random.choice(users)

    event = {
        "eventId": str(uuid.uuid4()),
        "userId":user_id,
        "action": random.choice(["login", "failed_login", "logout"]),
        "retryCount": 0
    }

    producer.send(
        "cybersecurity-logs",
        key=user_id,
        value=event
    )

    print(f"Sent: {event}")

    time.sleep(1)