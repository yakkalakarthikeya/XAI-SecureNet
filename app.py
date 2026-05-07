from flask import Flask, render_template, jsonify, request, redirect, session, url_for, send_from_directory
from wifi_scanner import scan_wifi
from ai_risk_engine import predict_risk

app = Flask(__name__, template_folder=".")
app.secret_key = "secret123"


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "HEMANTH" and password == "SANJANA":
            session["user"] = username
            return redirect(url_for("home"))

        return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/")
def home():
    if "user" not in session:
        return redirect("/login")

    return render_template("index.html")


@app.route("/data")
def data():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    networks = scan_wifi()

    analyzed_networks = []

    stats = {
        "total": 0,
        "safe": 0,
        "moderate": 0,
        "dangerous": 0
    }

    for network in networks:
        result = predict_risk(network)

        network["risk"] = result["risk"]
        network["confidence"] = result["confidence"]
        network["reasons"] = result["reasons"]

        stats["total"] += 1

        if result["risk"] == "Safe":
            stats["safe"] += 1
        elif result["risk"] == "Moderate":
            stats["moderate"] += 1
        elif result["risk"] == "Dangerous":
            stats["dangerous"] += 1

        analyzed_networks.append(network)

    return jsonify({
        "networks": analyzed_networks,
        "stats": stats
    })


if __name__ == "__main__":
    app.run(debug=True)