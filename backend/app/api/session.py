import pickle
import base64
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class SessionData(BaseModel):
    session_token: str

@router.post("/session/restore")
def restore_session(data: SessionData):
    try:
        raw_bytes = base64.b64decode(data.session_token)
        session_obj = pickle.loads(raw_bytes)
        
        return {"status": "restored", "user_id": session_obj.get("user_id")}
    except Exception:
        raise HTTPException(status_code=400, detail="Session restore failed")
