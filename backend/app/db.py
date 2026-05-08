import sqlite3
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# Simple mock DB connection for demo purposes
def get_db_connection():
    # In a real app, this would be a proper connection pool
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    conn.row_factory = sqlite3.Row
    
    # Initialize schema
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password_hash TEXT, email TEXT, is_admin BOOLEAN, role TEXT)")
    conn.execute("INSERT INTO users (username, password_hash, email, is_admin, role) VALUES ('admin', 'pbkdf2:sha256:150000$adminpass', 'admin@example.com', 1, 'admin')")
    conn.commit()
    
    return conn

db_conn = get_db_connection()

# SQLAlchemy Setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def execute_query(query):
    # DANGEROUS: Directly executing raw queries
    cursor = db_conn.cursor()
    cursor.execute(query)
    result = cursor.fetchall()
    db_conn.commit()
    return [dict(row) for row in result]
