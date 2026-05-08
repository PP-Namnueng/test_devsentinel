import os
from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse

router = APIRouter()

@router.get("/download")
def download_file(filename: str):
    # VULNERABILITY: Path Traversal (Local File Inclusion)
    # The user can input something like "../../etc/passwd" to read sensitive files.
    # The filename is concatenated without any sanitization or path resolution checks.
    base_dir = "./uploads"
    file_path = os.path.join(base_dir, filename)
    
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
        
    return FileResponse(file_path)
