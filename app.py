import os
import sqlite3
from flask import Flask, render_template_string

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "readings.db")
ALERT_LIMIT = 33.0

app = Flask(__name__)

PAGE = """
<!doctype html>
<html>
<head>
  <title>IoT Temperature Dashboard</title>
  <meta http-equiv="refresh" content="5">
  <style>
    body { font-family: Arial, sans-serif; margin: 40px; color: #222; }
    .cards { display: flex; gap: 16px; margin-bottom: 24px; flex-wrap: wrap; }
    .card { border: 1px solid #ccc; border-radius: 6px; padding: 16px; min-width: 160px; }
    .label { font-size: 13px; color: #666; }
    .value { font-size: 24px; font-weight: bold; }
    .alert { color: #b00020; }
    table { border-collapse: collapse; width: 100%; max-width: 600px; }
    th, td { border: 1px solid #ccc; padding: 8px; text-align: left; }
    th { background: #f2f2f2; }
    tr.hot td { background: #fde8e8; }
  </style>
</head>
<body>
  <h1>IoT Temperature Dashboard</h1>
  <div class="cards">
    <div class="card"><div class="label">Latest</div><div class="value">{{ latest }}°C</div></div>
    <div class="card"><div class="label">Average</div><div class="value">{{ average }}°C</div></div>
    <div class="card"><div class="label">Highest</div><div class="value">{{ highest }}°C</div></div>
    <div class="card"><div class="label">Alerts above {{ limit }}°C</div><div class="value alert">{{ alert_count }}</div></div>
  </div>
  <h2>Recent readings</h2>
  <table>
    <tr><th>ID</th><th>Temperature (°C)</th><th>Status</th></tr>
    {% for row_id, temp in recent %}
    <tr class="{{ 'hot' if temp > limit else '' }}">
      <td>{{ row_id }}</td>
      <td>{{ temp }}</td>
      <td>{{ 'ALERT' if temp > limit else 'OK' }}</td>
    </tr>
    {% endfor %}
  </table>
</body>
</html>
"""

@app.route("/")
def dashboard():
    conn = sqlite3.connect(DB_PATH)
    try:
        latest = conn.execute(
            "SELECT temperature FROM readings ORDER BY id DESC LIMIT 1"
        ).fetchone()
        average = conn.execute(
            "SELECT ROUND(AVG(temperature), 2) FROM readings"
        ).fetchone()[0]
        highest = conn.execute(
            "SELECT MAX(temperature) FROM readings"
        ).fetchone()[0]
        alert_count = conn.execute(
            "SELECT COUNT(*) FROM readings WHERE temperature > ?", (ALERT_LIMIT,)
        ).fetchone()[0]
        recent = conn.execute(
            "SELECT id, temperature FROM readings ORDER BY id DESC LIMIT 10"
        ).fetchall()
    finally:
        conn.close()

    return render_template_string(
        PAGE,
        latest=latest[0] if latest else "-",
        average=average if average is not None else "-",
        highest=highest if highest is not None else "-",
        alert_count=alert_count,
        recent=recent,
        limit=ALERT_LIMIT,
    )

if __name__ == "__main__":
    app.run(debug=True)