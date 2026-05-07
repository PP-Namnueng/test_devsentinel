import sqlite3

# Simple mock DB connection for demo purposes
def get_db_connection():
    # In a real app, this would be a proper connection pool
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    
    # Initialize schema
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT, email TEXT, is_admin BOOLEAN)")
    conn.execute("INSERT INTO users (username, password_hash, email, is_admin) VALUES ('admin', 'pbkdf2:sha256:150000$adminpass', 'admin@example.com', 1)")
    conn.commit()
    
    return conn

db_conn = get_db_connection()

def execute_query(query):
    # DANGEROUS: Directly executing raw queries
    cursor = db_conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    db_conn.commit()
    return [dict(row) for row in result]
