from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'people',
    bootstrap_servers = 'localhost:9092',
    value_deserializer = lambda m: json.loads(m.decode('utf-8')),
    auto_offset_reset = 'earliest'
)

for message in consumer:
    user = message.value
    print(f'Received user: {user}')