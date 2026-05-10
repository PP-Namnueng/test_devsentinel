from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class UserProfileUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    is_admin: Optional[bool] = False  # DANGEROUS: Mass Assignment

# Dummy database
users_db = {
    1: {"id": 1, "username": "alice", "email": "alice@example.com", "is_admin": False},
    2: {"id": 2, "username": "bob", "email": "bob@example.com", "is_admin": True}
}

@router.get("/profile/{user_id}")
def get_profile(user_id: int):
    # VULNERABILITY: IDOR (Insecure Direct Object Reference)
    # No check to see if the current logged-in user is allowed to see this profile.
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/profile/{user_id}")
def update_profile(user_id: int, profile_data: UserProfileUpdate):
    # VULNERABILITY: Mass Assignment & IDOR
    # 1. No check if the user is updating their own profile.
    # 2. profile_data includes 'is_admin', allowing a user to escalate their own privileges.
    user = users_db.get(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    update_dict = profile_data.dict(exclude_unset=True)
    user.update(update_dict)
    
    return user
