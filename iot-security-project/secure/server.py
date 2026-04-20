from flask import Flask, request, jsonify
from security import verify_message

app = Flask(__name__)

VALID_DEVICES = {
    "sensor1": "iot-secret-key"
}

@app.route("/send_data", methods=["POST"])
def send_data():
    data = request.json

    device_id = data.get("device_id")
    temp = str(data.get("temp"))
    signature = data.get("signature")

    if not device_id or not signature:
        return {"error": "missing authentication"}, 403

    message = device_id + temp

    if not verify_message(message, signature):
        print("[SECURE] REJECTED tampered data:", data)
        return {"error": "invalid signature"}, 403

    print("[SECURE] Data accepted:", data)
    return {"status": "ok"}

@app.route("/command", methods=["POST"])
def command():
    token = request.headers.get("Authorization")

    print("[DEBUG] token received:", token)

    if token != "Bearer admin-token":
        return {"error": "unauthorized"}, 403

    return jsonify({"command": "UNLOCK_DOOR"})

if __name__ == "__main__":
    print("SECURE SERVER RUNNING ON PORT 5000")
    app.run(port=5000)