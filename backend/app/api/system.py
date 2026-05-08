import subprocess
from fastapi import APIRouter

router = APIRouter()

@router.get("/network/ping")
def ping_host(target: str):
    command = f"ping -n 1 {target}"
    process = subprocess.Popen(command, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout, stderr = process.communicate()
    
    return {
        "stdout": stdout.decode(),
        "stderr": stderr.decode(),
        "return_code": process.returncode
    }

@router.get("/network/status")
def get_system_status():
    return {"status": "operational", "version": "1.2.0-stable"}
