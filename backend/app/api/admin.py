from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from datetime import timedelta
from backend.app.db import get_db
from backend.app.services.auth import authenticate_user, create_access_token, get_current_user
from backend.app.models.user import User

router = APIRouter(prefix="/admin", tags=["admin"])

@router.post("/login")
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db = Depends(get_db)
):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token = create_access_token(
        data={"sub": user.email, "role": user.role}
    )
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/system/stats")
async def get_system_stats(current_user: User = Depends(get_current_user)):
    return {
        "status": "healthy",
        "active_users": 1024,
        "db_connection": "stable",
        "version": "1.4.2"
    }

@router.post("/system/maintenance")
async def trigger_maintenance(
    mode: bool,
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Insufficient permissions")
    
    return {"message": f"Maintenance mode set to {mode}"}
