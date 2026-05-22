"""
FastAPI application entry point for the Contract Clause Analyzer & Risk Scorer.

Configures CORS, mounts API routes, and optionally serves the frontend
static files. Run with: uvicorn main:app --host 0.0.0.0 --port 8000
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from routers.documents import router
import os

app = FastAPI(
    title="Contract Clause Analyzer",
    description=(
        "AI-powered legal contract analysis tool that extracts clauses, "
        "scores risk levels, and provides RAG-based Q&A on uploaded documents. "
        "Features a demo mode that works without any API key."
    ),
    version="1.0.0"
)

# Configure CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router (must be before static file mount)
app.include_router(router)

# Serve frontend static files if the frontend directory exists
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
