import sqlite3

DB_FILE = "dental_clinic.db"

conn = sqlite3.connect(DB_FILE)
cur = conn.cursor()

# Enable foreign keys
cur.execute("PRAGMA foreign_keys = ON;")

# Create tables
cur.executescript("""
CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    phone_number TEXT,
    email TEXT,
    address TEXT,
    photo_path TEXT,
    upper_left_1 INTEGER DEFAULT 0,
    upper_left_2 INTEGER DEFAULT 0,
    upper_left_3 INTEGER DEFAULT 0,
    upper_left_4 INTEGER DEFAULT 0,
    upper_left_5 INTEGER DEFAULT 0,
    upper_left_6 INTEGER DEFAULT 0,
    upper_left_7 INTEGER DEFAULT 0,
    upper_right_1 INTEGER DEFAULT 0,
    upper_right_2 INTEGER DEFAULT 0,
    upper_right_3 INTEGER DEFAULT 0,
    upper_right_4 INTEGER DEFAULT 0,
    upper_right_5 INTEGER DEFAULT 0,
    upper_right_6 INTEGER DEFAULT 0,
    upper_right_7 INTEGER DEFAULT 0,
    lower_left_1 INTEGER DEFAULT 0,
    lower_left_2 INTEGER DEFAULT 0,
    lower_left_3 INTEGER DEFAULT 0,
    lower_left_4 INTEGER DEFAULT 0,
    lower_left_5 INTEGER DEFAULT 0,
    lower_left_6 INTEGER DEFAULT 0,
    lower_left_7 INTEGER DEFAULT 0,
    lower_right_1 INTEGER DEFAULT 0,
    lower_right_2 INTEGER DEFAULT 0,
    lower_right_3 INTEGER DEFAULT 0,
    lower_right_4 INTEGER DEFAULT 0,
    lower_right_5 INTEGER DEFAULT 0,
    lower_right_6 INTEGER DEFAULT 0,
    lower_right_7 INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount REAL DEFAULT 0,
    paid_amount REAL DEFAULT 0,
    remaining_amount REAL,
    discount_percent REAL DEFAULT 0
);

CREATE INDEX IF NOT EXISTS idx_patient_name ON patients(name);

CREATE TABLE IF NOT EXISTS doctors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    full_name TEXT,
    specialization TEXT
);

CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    treatment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    doctor_name TEXT,
    notes TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE SET NULL
);

CREATE INDEX IF NOT EXISTS idx_appointment_date ON appointments(date);

CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    description TEXT NOT NULL,
    amount REAL NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")

conn.commit()

# Verify tables
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print("Tables in database:", tables)

cur.close()
conn.close()
