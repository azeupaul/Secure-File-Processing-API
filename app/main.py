from fastapi import FastAPI

app = FastAPI(title="Secure File Processing API")

@app.get("/health")
def health():
    return {"status": "ok"}
