from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/send_data", methods=["POST"])
def send_data():
    data = request.json
    print("[INSECURE] Data received:", data)
    return {"status": "ok"}

@app.route("/command", methods=["POST"])
def command():
    print("[INSECURE] Command requested")
    return jsonify({"command": "UNLOCK_DOOR"})

if __name__ == "__main__":
    print("INSECURE SERVER RUNNING ON PORT 5000")
    app.run(port=5000)