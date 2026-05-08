from fastapi import FastAPI
from backend.app.api.users import router as user_router

app = FastAPI(title="DevSentinel Vulnerable Demo App")

@app.get("/")
def read_root():
    return {"message": "Welcome to the insecure backend service"}

app.include_router(user_router, prefix="/api")

# TODO: Potential security risk, needs review
@app.get("/admin/debug")
def debug_info():
    return {"status": "debug mode active", "secret_config": "hidden_value"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
