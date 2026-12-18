
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ==================================
# DATA STORAGE
# ==================================

# Pin states received from webpage
pin_data = {}

# Pin readings received from ESP8266
esp_data = {}


@app.route("/")
def home():
    return jsonify({
        "status": "working",
        "message": "ESP8266 API running"
    })


# ==================================
# 1. RECEIVE PIN STATES FROM WEBPAGE
# ==================================

@app.route("/updat", methods=["POST"])
def updat():

    global pin_data

    dct = request.get_json()

    if not isinstance(dct, dict):
        return jsonify({
            "error": "Invalid JSON dictionary"
        }), 400

    pin_data = dct

    print("Received pin states:", pin_data)

    return jsonify({
        "status": "received",
        "data": pin_data
    })


# ==================================
# 2. RESET PIN STATES
# ==================================

@app.route("/reset", methods=["POST"])
def reset():

    global pin_data

    pin_data = {}

    return jsonify({
        "status": "reset successful"
    })


# ==================================
# 3. SEND PIN STATES TO ESP8266
# ==================================

@app.route("/getpins", methods=["GET"])
def getpins():

    return jsonify(pin_data)


# ==================================
# 4. RECEIVE ALL PIN READINGS
# FROM ESP8266
# ==================================

@app.route("/senddata", methods=["POST"])
def senddata():

    global esp_data

    dct = request.get_json()

    if not isinstance(dct, dict):
        return jsonify({
            "error": "Invalid JSON dictionary"
        }), 400

    esp_data.update(dct)

    print("Received ESP8266 pin readings:", esp_data)

    return jsonify({
        "status": "ESP8266 data received",
        "data": esp_data
    })


# ==================================
# 5. SEND PIN READINGS TO WEBPAGE
# ==================================

@app.route("/getdata", methods=["GET"])
def getdata():

    return jsonify(esp_data)


# ==================================
# 6. CLEAR ESP8266 READINGS
# ==================================

@app.route("/cleardata", methods=["POST"])
def cleardata():

    global esp_data

    esp_data = {}

    return jsonify({
        "status": "ESP data cleared"
    })


# ==================================
# RUN SERVER
# ==================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
