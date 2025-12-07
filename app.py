from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow website to call the server

@app.post("/triangle-area")
def compute_area():
    data = request.json
    a = float(data["a"])
    b = float(data["b"])
    c = float(data["c"])

    # Heron's Formula
    s = (a + b + c) / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

    return jsonify({"area": area})

app.run(debug=True)
