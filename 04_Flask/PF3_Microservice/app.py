from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify(status="ok", service="PF3 microservice")

@app.route("/hello", methods=["GET"])
def hello():
    name = request.args.get("name", "world")
    return jsonify(message=f"Hello {name}")

@app.route("/data", methods=["POST"])
def data():
    payload = request.json
    if not payload:
        return jsonify(error="No JSON received"), 400

    return jsonify(
        received=payload,
        status="success"
    ), 201

if __name__ == "__main__":
    app.run(debug=True)
