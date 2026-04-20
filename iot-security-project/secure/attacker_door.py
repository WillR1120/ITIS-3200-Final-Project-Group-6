import requests

while True:
    input("Press ENTER (ATTACKER)...")

    r = requests.post(
        "http://127.0.0.1:5000/command"
    )

    print("ATTACK RESPONSE:", r.json())