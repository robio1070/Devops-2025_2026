from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        start = request.form["start"]
        end = request.form["end"]
        return f"<p>Start: {start} – Eind: {end}</p>"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
