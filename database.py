import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("rates.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exchange_rates (
            date TEXT,
            usd_inr REAL,
            eur_inr REAL
        )
    """)
    conn.commit()
    conn.close()

def insert_rate(usd, eur):
    conn = sqlite3.connect("rates.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO exchange_rates VALUES (?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M"), usd, eur)
    )

    conn.commit()
    conn.close()

def fetch_history():
    conn = sqlite3.connect("rates.db")
    df = conn.execute("SELECT * FROM exchange_rates").fetchall()
    conn.close()
    return df
