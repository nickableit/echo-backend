# Run FastAPI with uvicorn in reload mode
# Usage: .\run-dev.ps1
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
