"""
FastAPI Main Application
RAG System Recommendation API
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.api.routes import router

app = FastAPI(
    title="RAG System Recommendation API",
    description="Intelligent RAG system recommendation engine with code generation and documentation",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(router, prefix="/api/v1", tags=["RAG Recommendations"])

# Mount static files for UI
import os
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/")
async def root():
    """Root endpoint - serves the UI"""
    try:
        return FileResponse("app/static/index.html")
    except Exception:
        # Fallback to API info if UI not available
        return {
            "message": "RAG System Recommendation API",
            "version": "1.0.0",
            "docs": "/docs",
            "ui": "/static/index.html",
            "endpoints": {
                "recommend": "/api/v1/recommend",
                "rag_systems": "/api/v1/rag-systems",
                "compare": "/api/v1/compare",
                "frameworks": "/api/v1/frameworks"
            }
        }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
