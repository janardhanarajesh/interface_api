from flask_cors import CORS
from flask import Flask, jsonify, request

app = Flask(__name__)
CORS(app)
# Stores the latest pin states
pin_data = {}

@app.route("/")
def home():
    return jsonify({"status": "working"})

# JavaScript sends pin states here
@app.route("/updat", methods=["POST"])
def updat():
    global pin_data

    dct = request.get_json()

    if not isinstance(dct, dict):
        return jsonify({"error": "Invalid JSON dictionary"}), 400

    pin_data = dct

    print("Received dictionary:", pin_data)

    return jsonify({
        "status": "received",
        "data": pin_data
    })
@app.route("/reset", methods=["POST"])
def reset():
    global pin_data
    pin_data = {}
    return jsonify({"status": "reset successful"})
# ESP8266 gets pin states from here
@app.route("/getpins", methods=["GET"])
def getpins():
    return jsonify(pin_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
