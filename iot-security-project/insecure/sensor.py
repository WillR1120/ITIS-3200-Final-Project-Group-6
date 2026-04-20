import requests
import time
import random

DEVICE_ID = "sensor1"

while True:
    temp = random.randint(60, 90)

    requests.post("http://127.0.0.1:5000/send_data", json={
        "device_id": DEVICE_ID,
        "temp": temp
    })

    print("Sent temperature:", temp)
    time.sleep(3)