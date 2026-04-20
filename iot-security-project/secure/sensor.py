import requests
import time
import random
from security import sign_message

DEVICE_ID = "sensor1"

while True:
    temp = random.randint(60, 90)

    message = DEVICE_ID + str(temp)
    signature = sign_message(message)

    requests.post("http://127.0.0.1:5000/send_data", json={
        "device_id": DEVICE_ID,
        "temp": temp,
        "signature": signature
    })

    print("[SECURE SENSOR] Sent:", temp)
    time.sleep(3)