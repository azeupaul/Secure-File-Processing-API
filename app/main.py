from fastapi import FastAPI
from app.api.routes.files import router as files_router

app = FastAPI(title="Secure File Processing API")

app.include_router(files_router)

@app.get("/health")
def health():
    return {"status": "ok"}
