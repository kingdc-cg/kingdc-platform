import sqlite3

DB_NAME = "king.db"

def get_connection():
    return sqlite3.connect(DB_NAME,check_same_thread=False)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(''' 
CREATE TABLE IF NOT EXISTS users(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   username TEXT,
                   email TEXT,
                   business TEXT)
                   ''')
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS questionnaire(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   business_type TEXT,
                   purpose TEXT)
                   ''')
    
    conn.commit()
    conn.close()

def verify_user(username, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username = ? AND email = ?", (username, email))
    user = cursor.fetchone()
    conn.close()
    return user is not None