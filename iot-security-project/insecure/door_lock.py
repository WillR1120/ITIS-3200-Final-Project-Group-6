import requests

while True:
    input("Press ENTER to request door command...")

    r = requests.post("http://127.0.0.1:5000/command")
    print("Server response:", r.json())