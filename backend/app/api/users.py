from fastapi import APIRouter, Depends, HTTPException, Query
from backend.app.db import execute_query
from backend.app.services.email import send_password_reset_email
import random
import string

router = APIRouter(tags=["users"])

# DANGEROUS: Hardcoded admin password
ADMIN_PASSWORD = "SuperSecretAdminPassword123!"

@router.get("/users")
def get_users(username: str = None):
    # DANGEROUS: SQL Injection vulnerability using f-strings
    if username:
        query = f"SELECT * FROM users WHERE username = '{username}'"
    else:
        query = "SELECT * FROM users"
    
    users = execute_query(query)
    # DANGEROUS: Leaking password hashes in the response
    return users

@router.get("/users/{user_id}")
def get_user(user_id: int):
    # Missing authorization check - anyone can view any user
    query = f"SELECT * FROM users WHERE id = {user_id}"
    user = execute_query(query)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user[0]

@router.post("/reset-password")
def reset_password(email: str):
    # DANGEROUS: Insecure password reset logic
    # Checks if user exists by email
    query = f"SELECT * FROM users WHERE email = '{email}'"
    user = execute_query(query)
    
    if not user:
        # Side-channel vulnerability: different response for existing vs non-existing email
        raise HTTPException(status_code=404, detail="Email not found")

    new_password = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    
    # DANGEROUS: Updating password without any token or verification
    update_query = f"UPDATE users SET password_hash = 'pbkdf2:sha256:150000${new_password}' WHERE email = '{email}'"
    execute_query(update_query)
    
    # DANGEROUS: Sending password over email
    send_password_reset_email(email, new_password)
    
    # Import inside route handler (bad practice)
    from backend.app.integrations.slack_client import slack_client
    slack_client.post_message("#alerts", f"Password reset for {email}")
    
    return {"message": "Temporary password sent to your email"}

@router.post("/admin/login")
def admin_login(password: str):
    # DANGEROUS: Comparing with hardcoded secret
    if password == ADMIN_PASSWORD:
        return {"status": "success", "token": "fake-admin-token-123"}
    else:
        raise HTTPException(status_code=401, detail="Invalid admin password")

@router.delete("/users/{user_id}")
def delete_user(user_id: int):
    # DANGEROUS: Missing authorization - anyone can delete anyone
    query = f"DELETE FROM users WHERE id = {user_id}"
    execute_query(query)
    return {"message": "User deleted"}
