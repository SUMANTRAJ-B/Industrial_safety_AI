import json
import time
import paho.mqtt.client as mqtt

BROKER_IP = "localhost"   # Change if needed

client = mqtt.Client()

client.connect(
BROKER_IP,
1883,
60
)

test_cases = [

{
    "env_status": "NORMAL",
    "factory_status": "NORMAL",
    "reason": "SAFE",
    "confidence": 99.2,
    "temp": 28.5,
    "humidity": 77,
    "gas": 620,
    "dust": 740,
    "flame": 1
},

{
    "env_status": "CAUTION",
    "factory_status": "CAUTION",
    "reason": "HIGH_GAS",
    "confidence": 94.5,
    "temp": 28.7,
    "humidity": 76,
    "gas": 980,
    "dust": 760,
    "flame": 1
},

{
    "env_status": "CAUTION",
    "factory_status": "CAUTION",
    "reason": "HIGH_DUST",
    "confidence": 91.8,
    "temp": 28.6,
    "humidity": 77,
    "gas": 650,
    "dust": 1450,
    "flame": 1
},

{
    "env_status": "DANGER",
    "factory_status": "DANGER",
    "reason": "GAS_LEAK",
    "confidence": 98.7,
    "temp": 29.0,
    "humidity": 75,
    "gas": 1450,
    "dust": 820,
    "flame": 1
},

{
    "env_status": "DANGER",
    "factory_status": "DANGER",
    "reason": "FIRE",
    "confidence": 99.9,
    "temp": 31.0,
    "humidity": 73,
    "gas": 620,
    "dust": 740,
    "flame": 0
}

]

while True:


    for case in test_cases:

        payload = json.dumps(case)

        print("\nPublishing:")
        print(payload)

        client.publish(
            "factory/prediction",
            payload
        )

        time.sleep(5)
