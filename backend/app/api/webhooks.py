import requests
from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.post("/webhook/test")
def test_webhook_url(url: str):
    try:
        response = requests.get(url, timeout=5)
        return {"status_code": response.status_code, "content": response.text[:100]}
    except requests.exceptions.RequestException:
        raise HTTPException(status_code=400, detail="Failed to reach the webhook URL")
