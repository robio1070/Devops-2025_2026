from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def do_login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "admin" and password == "admin123":
        return render_template("success.html", success=True)
    else:
        return render_template("success.html", success=False)

if __name__ == "__main__":
    app.run(debug=True)
