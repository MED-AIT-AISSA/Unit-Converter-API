from flask import Flask, request, jsonify, send_from_directory
from unit_converter import UnitConverter
import os

app = Flask(__name__, static_folder="static")
converter = UnitConverter()

# -----------------------
# SERVE FRONTEND
# -----------------------
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


# -----------------------
# HELP ENDPOINT
# -----------------------
@app.route("/help", methods=["GET"])
def help():
    return jsonify({
        "description": "Unit Converter API",
        "usage": {
            "endpoint": "/convert",
            "method": "POST"
        },
        "allowed_units": {
            "length": ["mi", "km"],
            "temperature": ["c", "f"]
        }
    })


# -----------------------
# CONVERT ENDPOINT
# -----------------------
@app.route("/convert", methods=["POST"])
def convert():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing JSON body"}), 400

    for field in ("value", "from_unit", "to_unit"):
        if field not in data:
            return jsonify({"error": f"Missing field: {field}"}), 400

    try:
        value = float(data["value"])
    except:
        return jsonify({"error": "value must be a number"}), 400

    try:
        result = converter.convert(value, data["from_unit"], data["to_unit"])
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    return jsonify({
        "result": result,
        "unit": data["to_unit"]
    })


if __name__ == "__main__":
    app.run(debug=True)
