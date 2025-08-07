import json
import uuid

import paho.mqtt.client as mqtt

BROKER_HOST = "localhost"
BROKER_PORT = 1883
DEVICE_UUID = hex(uuid.getnode())

client = mqtt.Client(client_id=DEVICE_UUID)

print(DEVICE_UUID)

def connect(client, userdata, flags, rc):
    client.subscribe(f"dispenser/{DEVICE_UUID}/register")
    payload = {"uuid": DEVICE_UUID}
    client.publish(f"dispenser/{DEVICE_UUID}/register", json.dumps(payload))
    print("등록 요청 전송 완료")


client.on_connect = connect
client.connect(BROKER_HOST, BROKER_PORT,600)
client.loop_forever()


