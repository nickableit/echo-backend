import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from app.core.config import settings

router = APIRouter()

@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    # Basic validation
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")

    # Size guard (best-effort, relies on client/body; hard limit via reverse proxy later)
    # For now we skip streaming size enforcement and trust MAX_UPLOAD_MB for future nginx.

    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    save_path = os.path.join(settings.UPLOAD_DIR, file.filename)

    # Save to disk
    with open(save_path, "wb") as out:
        while True:
            chunk = await file.read(1024 * 1024)  # 1MB chunks
            if not chunk:
                break
            out.write(chunk)

    # Minimal response (Phase 2 will extract real metadata)
    return JSONResponse({
        "filename": file.filename,
        "saved_to": save_path.replace("\\", "/"),
        "message": "Upload received.",
    })
