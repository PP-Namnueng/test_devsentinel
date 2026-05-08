import sqlite3
from fastapi import APIRouter, Depends

router = APIRouter()

def get_db():
    db = sqlite3.connect("test.db")
    try:
        yield db
    finally:
        db.close()

@router.get("/users/search")
def search_users(username: str, db: sqlite3.Connection = Depends(get_db)):
    # VULNERABILITY: SQL Injection
    # The username is directly interpolated into the query string.
    cursor = db.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    return cursor.fetchall()
