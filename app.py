from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

latest_data = {
    "water_level": 0,
    "status": "SAFE"
}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/update", methods=["POST"])
def update_data():

    data = request.get_json()

    water_level = data["water_level"]
    status = data["status"]

    latest_data["water_level"] = water_level
    latest_data["status"] = status

    conn = sqlite3.connect("flood.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO flood_logs (water_level, status) VALUES (?, ?)",
        (water_level, status)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Data received"})


@app.route("/data")
def get_data():
    return jsonify(latest_data)


@app.route("/history")
def history():

    conn = sqlite3.connect("flood.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT water_level, status, created_at
        FROM flood_logs
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    conn.close()

    return jsonify(rows)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)