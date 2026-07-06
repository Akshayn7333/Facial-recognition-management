import sqlite3
from pathlib import Path

# =====================================
# DATABASE LOCATION
# =====================================

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "faces.db"

print("Loaded database:", DB_PATH)


# =====================================
# CREATE TABLE
# =====================================

def initialize_database():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


initialize_database()


# =====================================
# ADD USER
# =====================================

def add_user(user_id, name):

    print(f"Adding user: {user_id} - {name}")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT OR REPLACE INTO users (id, name) VALUES (?, ?)",
        (user_id, name)
    )

    conn.commit()
    conn.close()


# =====================================
# GET USER
# =====================================

def get_user(user_id):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM users WHERE id=?",
        (user_id,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return result[0]

    return "Unknown"


# =====================================
# DELETE USER
# =====================================

def delete_user(user_id):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM users WHERE id=?",
        (user_id,)
    )

    conn.commit()
    conn.close()


# =====================================
# GET ALL USERS
# =====================================

def get_all_users():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")

    users = cursor.fetchall()

    conn.close()

    return users