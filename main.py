from fastapi import FastAPI
from backend.app.api.users import router as user_router
from backend.app.api.admin import router as admin_router
from backend.app.db import engine
from backend.app.models.user import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="DevSentinel Vulnerable Demo App")

@app.get("/")
def read_root():
    return {"message": "Welcome to the insecure backend service"}

app.include_router(user_router, prefix="/api")
app.include_router(admin_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
