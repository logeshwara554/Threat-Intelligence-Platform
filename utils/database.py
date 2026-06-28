import sqlite3

DB_NAME = "database.db"

def connect():
    return sqlite3.connect(DB_NAME)
