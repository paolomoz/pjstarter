from fastapi import FastAPI

from .config import settings

app = FastAPI(title=settings.app_name)


@app.get("/")
async def root():
    return {"message": "Hello from {{PROJECT_NAME}}"}


@app.get("/health")
async def health():
    return {"status": "ok"}
