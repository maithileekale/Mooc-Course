import paho.mqtt.publish as publish
import random
import time

broker = "broker.hivemq.com"
topic = "waste/level"

while True:
    level = random.randint(0, 100)

    publish.single(
        topic,
        payload=level,
        hostname=broker
    )

    print("Waste Level:", level)

    time.sleep(5)