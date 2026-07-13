import sqlite3
import os

DB_NAME = "trading_journal.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tanggal TEXT,
            pasangan TEXT,
            timeframe TEXT,
            rsi REAL,
            adx REAL,
            macd TEXT,
            ma_sma TEXT,
            support_resistance TEXT,
            entry_price REAL,
            stop_loss REAL,
            take_profit REAL,
            risk_ratio REAL,
            posisi TEXT,
            style TEXT,
            lot_size REAL,
            pnl REAL,
            status TEXT,
            screenshot_path TEXT,
            keterangan TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print(f"Database {DB_NAME} initialized.")
