from kafka import KafkaProducer
from faker import Faker
import json
import time

fake = Faker()
topic = 'people'

producer = KafkaProducer(
    bootstrap_servers = 'localhost:9092',
    value_serializer = lambda v: json.dumps(v).encode('utf-8')
)

def generate_user():
    return{
        'name': fake.name(),
        'address': fake.address(),
        'email': fake.email()
    }

while True:
    user = generate_user()
    producer.send(topic, value=user)
    producer.flush()
    print(f'Sent user : {user}')

    time.sleep(3)



