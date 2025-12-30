import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect("rates.db")
    c = conn.cursor()
    c.execute("""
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
    c = conn.cursor()
    c.execute(
        "INSERT INTO exchange_rates VALUES (?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), usd, eur)
    )
    conn.commit()
    conn.close()

def get_last_entry_time():
    conn = sqlite3.connect("rates.db")
    c = conn.cursor()
    c.execute("SELECT date FROM exchange_rates ORDER BY date DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def fetch_history_df():
    conn = sqlite3.connect("rates.db")
    df = sqlite3.connect("rates.db").execute(
        "SELECT * FROM exchange_rates"
    ).fetchall()
    conn.close()
    return df
