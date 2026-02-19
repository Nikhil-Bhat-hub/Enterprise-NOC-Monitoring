import sqlite3

def connect():
    return sqlite3.connect("noc.db", check_same_thread=False)

def create_tables():
    conn = connect()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        event TEXT,
        value TEXT,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()

def insert_log(event, value, timestamp):
    conn = connect()
    c = conn.cursor()
    c.execute("INSERT INTO logs (event,value,timestamp) VALUES (?,?,?)",
              (event, value, timestamp))
    conn.commit()
    conn.close()
