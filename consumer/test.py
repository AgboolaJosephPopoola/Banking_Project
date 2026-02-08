from kafka import KafkaConsumer
import json

# We will NOT specify a topic name. We will subscribe using a Pattern.
# This listens to ANY topic that starts with 'banking'
consumer = KafkaConsumer(
    bootstrap_servers='127.0.0.1:9092',
    auto_offset_reset='earliest',
    group_id='ultimate_spy_group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

# Subscribe to all topics matching a pattern
consumer.subscribe(pattern='^banking.*') 

print("📡 SPY ACTIVE: Listening for ANY message starting with 'banking'...")

try:
    for message in consumer:
        print(f"📍 FOUND DATA! Topic: {message.topic}")
        print(f"   Content: {message.value.get('payload', {}).get('after', 'No Payload')}")
except KeyboardInterrupt:
    print("Stopping...")