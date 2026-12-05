\# IoT Temperature Dashboard



A Python project that simulates temperature sensor readings, stores them in SQLite, runs SQL queries for summary statistics and threshold alerts, and shows the results on a Flask web dashboard.



\## Features

\- Generates simulated temperature readings

\- Stores readings in a SQLite database

\- SQL queries for latest reading, average, highest value and alerts above a limit

\- Flask dashboard with summary cards and recent readings, auto-refreshing every 5 seconds



\## Tools

Python 3.14, SQLite, Flask, HTML/CSS



\## How to run

1\. Install Flask: `py -m pip install flask`

2\. Generate readings: `py generator.py`

3\. Start the dashboard: `py app.py`

4\. Open http://127.0.0.1:5000 in your browser

