import random
import sqlite3

ALERT_LIMIT = 33.0

def generate_temperature():
    """Return a simulated temperature reading in degrees Celsius."""
    return round(random.uniform(20.0, 35.0), 2)

def generate_readings(count):
    """Return a list of simulated temperature readings."""
    readings = []
    for _ in range(count):
        readings.append(generate_temperature())
    return readings

def create_table(conn):
    """Create the readings table if it doesn't already exist."""
    conn.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL NOT NULL
        )
    """)
    conn.commit()

def save_readings(conn, readings):
    """Insert each reading as a new row in the table."""
    conn.executemany(
        "INSERT INTO readings (temperature) VALUES (?)",
        [(r,) for r in readings]
    )
    conn.commit()

def get_latest(conn):
    """Return the most recent reading as (id, temperature)."""
    return conn.execute(
        "SELECT id, temperature FROM readings ORDER BY id DESC LIMIT 1"
    ).fetchone()

def get_average(conn):
    """Return the average temperature across all readings."""
    return conn.execute(
        "SELECT ROUND(AVG(temperature), 2) FROM readings"
    ).fetchone()[0]

def get_highest(conn):
    """Return the highest temperature recorded."""
    return conn.execute(
        "SELECT MAX(temperature) FROM readings"
    ).fetchone()[0]

def get_alerts(conn, limit):
    """Return every reading above the limit as (id, temperature)."""
    return conn.execute(
        "SELECT id, temperature FROM readings WHERE temperature > ? ORDER BY id",
        (limit,)
    ).fetchall()

if __name__ == "__main__":
    conn = sqlite3.connect("readings.db")
    create_table(conn)
    save_readings(conn, generate_readings(5))
    print("Latest:", get_latest(conn))
    print("Average:", get_average(conn))
    print("Highest:", get_highest(conn))

    alerts = get_alerts(conn, ALERT_LIMIT)
    print(f"Alerts above {ALERT_LIMIT}°C: {len(alerts)}")
    for row_id, temp in alerts:
        print(f"  Reading {row_id}: {temp}°C")
    conn.close()