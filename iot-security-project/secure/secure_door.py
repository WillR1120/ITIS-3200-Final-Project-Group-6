import requests

while True:
    input("Press ENTER (SECURE user)...")

    r = requests.post(
        "http://127.0.0.1:5000/command",
        headers={"Authorization": "Bearer admin-token"}
    )

    print("SECURE RESPONSE:", r.json())