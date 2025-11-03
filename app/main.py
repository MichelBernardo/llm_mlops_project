from fastapi import FastAPI
from app.api.routers import classify
from app.db import models
from app.db.database import engine


models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LLM Guard API",
    description="API for LLMs classfication and monitoring (MLOps/LLMOps)",
    version="0.1.0"
)

app.include_router(
    classify.router,
    prefix="/api/v1",
    tags=["Classification"]
)

@app.get("/", tags=["Root"])
def read_root():
    return {
        "message": "LLM Guard API is now operational!"
    }