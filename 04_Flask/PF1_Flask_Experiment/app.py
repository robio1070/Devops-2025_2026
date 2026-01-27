from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/hello")
def hello():
    name = request.args.get("name", "world")
    return f"Hello {name}!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
