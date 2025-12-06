
import sqlite3
import os
import sys

DB_NAME = "dental_clinic.db"

def get_db_path():
    """
    Returns the correct path to the SQLite DB for:
    - normal Python run
    - PyInstaller EXE build
    """
    if getattr(sys, "frozen", False):  # Running from PyInstaller EXE
        # Place the DB in the same folder as the EXE
        return os.path.join(os.path.dirname(sys.executable), DB_NAME)
    
    # Running from source code
    return os.path.join(os.path.dirname(__file__), DB_NAME)

def get_connection():
    """
    Returns a SQLite connection with foreign keys enabled.
    """
    conn = sqlite3.connect(get_db_path())
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn
