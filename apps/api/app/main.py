from fastapi import FastAPI
from app.routers import auth

app = FastAPI(title="NEXUS AI API", version="0.1.0")

app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to NEXUS AI API", "status": "running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
