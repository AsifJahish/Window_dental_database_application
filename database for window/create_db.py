

# import sqlite3
# import bcrypt

# def create_database():
#     conn = sqlite3.connect("dental_clinic.db")
#     cur = conn.cursor()

#     # Enable foreign keys
#     cur.execute("PRAGMA foreign_keys = ON;")

#     # ==========================
#     # ADMIN TABLE
#     # ==========================
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS admin (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT NOT NULL UNIQUE,
#         password TEXT NOT NULL
#     );
#     """)

#     # ---- Insert default admin if not exists ----
#     # cur.execute("SELECT * FROM admin WHERE username='admin'")
#     # if not cur.fetchone():
#     #     cur.execute("INSERT INTO admin (username, password) VALUES (?, ?)", ("admin", "admin123"))

# # Insert default admin if not exists
#     cur.execute("SELECT * FROM admin WHERE username='admin'")
#     if not cur.fetchone():

#         password = "admin123"
#         hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
#         cur.execute("INSERT INTO admin (username, password) VALUES (?, ?)", ("admin", hashed))



#     # ==========================
#     # PATIENTS TABLE
#     # ==========================
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS patients (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER,
#         phone_number TEXT,
#         email TEXT,
#         address TEXT,
#         photo_path TEXT,

#         upper_left_1 INTEGER DEFAULT 0,
#         upper_left_2 INTEGER DEFAULT 0,
#         upper_left_3 INTEGER DEFAULT 0,
#         upper_left_4 INTEGER DEFAULT 0,
#         upper_left_5 INTEGER DEFAULT 0,
#         upper_left_6 INTEGER DEFAULT 0,
#         upper_left_7 INTEGER DEFAULT 0,

#         upper_right_1 INTEGER DEFAULT 0,
#         upper_right_2 INTEGER DEFAULT 0,
#         upper_right_3 INTEGER DEFAULT 0,
#         upper_right_4 INTEGER DEFAULT 0,
#         upper_right_5 INTEGER DEFAULT 0,
#         upper_right_6 INTEGER DEFAULT 0,
#         upper_right_7 INTEGER DEFAULT 0,

#         lower_left_1 INTEGER DEFAULT 0,
#         lower_left_2 INTEGER DEFAULT 0,
#         lower_left_3 INTEGER DEFAULT 0,
#         lower_left_4 INTEGER DEFAULT 0,
#         lower_left_5 INTEGER DEFAULT 0,
#         lower_left_6 INTEGER DEFAULT 0,
#         lower_left_7 INTEGER DEFAULT 0,

#         lower_right_1 INTEGER DEFAULT 0,
#         lower_right_2 INTEGER DEFAULT 0,
#         lower_right_3 INTEGER DEFAULT 0,
#         lower_right_4 INTEGER DEFAULT 0,
#         lower_right_5 INTEGER DEFAULT 0,
#         lower_right_6 INTEGER DEFAULT 0,
#         lower_right_7 INTEGER DEFAULT 0,

#         created_at TEXT DEFAULT CURRENT_TIMESTAMP,
#         total_amount REAL DEFAULT 0,
#         paid_amount REAL DEFAULT 0,
#         remaining_amount REAL,
#         discount_percent REAL DEFAULT 0
#     );
#     """)

#     # Index for fast search by patient name
#     cur.execute("CREATE INDEX IF NOT EXISTS idx_patient_name ON patients(name);")

#     # ==========================
#     # DOCTORS TABLE
#     # ==========================
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS doctors (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         username TEXT NOT NULL UNIQUE,
#         password TEXT NOT NULL,
#         full_name TEXT,
#         specialization TEXT
#     );
#     """)

#     # ==========================
#     # APPOINTMENTS TABLE
#     # ==========================
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS appointments (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,

#         patient_id INTEGER,
#         doctor_id INTEGER,

#         date TEXT NOT NULL,
#         time TEXT NOT NULL,

#         treatment TEXT,
#         created_at TEXT DEFAULT CURRENT_TIMESTAMP,
#         doctor_name TEXT,
#         notes TEXT,

#         FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
#         FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE SET NULL
#     );
#     """)

#     # Appointment date index
#     cur.execute("CREATE INDEX IF NOT EXISTS idx_appointment_date ON appointments(date);")

#     # ==========================
#     # EXPENSES TABLE
#     # ==========================
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS expenses (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         description TEXT NOT NULL,
#         amount REAL NOT NULL,
#         created_at TEXT DEFAULT CURRENT_TIMESTAMP
#     );
#     """)

#     conn.commit()
#     conn.close()
#     print("SQLite database 'dental_clinic.db' created successfully with default admin!")

# # Run it
# if __name__ == "__main__":
#     create_database()

import sys
import os
import sqlite3
import bcrypt

DB_NAME = "dental_clinic.db"

# ---------------- Database Helpers ----------------
def get_db_path():
    """Return path to DB for both EXE and source code"""
    if getattr(sys, "frozen", False):  # running as PyInstaller EXE
        return os.path.join(os.path.dirname(sys.executable), DB_NAME)
    return os.path.join(os.path.dirname(__file__), DB_NAME)


def create_database():
    """Create database and tables with default admin if not exists"""
    db_path = get_db_path()
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("PRAGMA foreign_keys = ON;")

    # ----- ADMIN TABLE -----
    cur.execute("""
    CREATE TABLE IF NOT EXISTS admin (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
    );
    """)
    # Insert default admin if not exists
    cur.execute("SELECT * FROM admin WHERE username='admin'")
    if not cur.fetchone():
        password = "admin123"
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        cur.execute("INSERT INTO admin (username, password) VALUES (?, ?)", ("admin", hashed))

    # ----- PATIENTS TABLE -----
    cur.execute("""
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
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        total_amount REAL DEFAULT 0,
        paid_amount REAL DEFAULT 0,
        remaining_amount REAL,
        discount_percent REAL DEFAULT 0
    );
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_patient_name ON patients(name);")

    # ----- DOCTORS TABLE -----
    cur.execute("""
    CREATE TABLE IF NOT EXISTS doctors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        full_name TEXT,
        specialization TEXT
    );
    """)

    # ----- APPOINTMENTS TABLE -----
    cur.execute("""
    CREATE TABLE IF NOT EXISTS appointments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        patient_id INTEGER,
        doctor_id INTEGER,
        date TEXT NOT NULL,
        time TEXT NOT NULL,
        treatment TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        doctor_name TEXT,
        notes TEXT,
        FOREIGN KEY (patient_id) REFERENCES patients(id) ON DELETE CASCADE,
        FOREIGN KEY (doctor_id) REFERENCES doctors(id) ON DELETE SET NULL
    );
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_appointment_date ON appointments(date);")

    # ----- EXPENSES TABLE -----
    cur.execute("""
    CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        description TEXT NOT NULL,
        amount REAL NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    conn.close()
    print(f"Database created at {db_path} with default admin 'admin/admin123'.")


# Run the script directly
if __name__ == "__main__":
    create_database()
