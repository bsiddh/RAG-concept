
from fastapi import FastAPI

app = FastAPI(
    title="RAG LLM API",
    description="Retrieval Augmented Generation API",
    version="1.0.0"
)

@app.get("/")
async def home():
    return {
        "message": "RAG LLM API is running!",
        "status": "success"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }
