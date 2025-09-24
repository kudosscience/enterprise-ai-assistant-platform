"""
Enterprise AI Assistant Platform
Main application entry point demonstrating GenAI capabilities for Accenture role.
"""

import os
import asyncio
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from dotenv import load_dotenv

from api.routes import agents, rag, knowledge_graph, health
from core.config import Settings
from core.logging import setup_logging
from mlops.monitoring import setup_monitoring

# Load environment variables
load_dotenv()

# Setup logging
logger = setup_logging()

# Load settings
settings = Settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan management"""
    logger.info("🚀 Starting Enterprise AI Assistant Platform")
    
    # Initialize monitoring
    setup_monitoring()
    
    # Initialize databases and services
    await initialize_services()
    
    yield
    
    logger.info("🛑 Shutting down Enterprise AI Assistant Platform")

# Create FastAPI application
app = FastAPI(
    title="Enterprise AI Assistant Platform",
    description="Comprehensive GenAI platform demonstrating enterprise-level AI capabilities",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(agents.router, prefix="/api/v1/agents", tags=["Multi-Agent AI"])
app.include_router(rag.router, prefix="/api/v1/rag", tags=["RAG System"])
app.include_router(knowledge_graph.router, prefix="/api/v1/kg", tags=["Knowledge Graph"])

@app.get("/")
async def root():
    """Root endpoint with platform information"""
    return {
        "platform": "Enterprise AI Assistant Platform",
        "version": "1.0.0",
        "description": "GenAI demonstration for Accenture Data Scientist role",
        "features": [
            "Multi-agent AI workflows",
            "RAG with knowledge graphs", 
            "LLM provider integration",
            "Advanced prompt engineering",
            "MLOps capabilities"
        ],
        "endpoints": {
            "docs": "/docs",
            "health": "/health",
            "agents": "/api/v1/agents",
            "rag": "/api/v1/rag", 
            "knowledge_graph": "/api/v1/kg"
        }
    }

async def initialize_services():
    """Initialize all platform services"""
    try:
        logger.info("🔧 Initializing platform services...")
        
        # Initialize vector databases
        from rag.vector_store import ChromaDBManager
        chroma_manager = ChromaDBManager()
        await chroma_manager.initialize()
        
        # Initialize knowledge graph
        from knowledge_graph.neo4j_manager import Neo4jManager
        kg_manager = Neo4jManager()
        await kg_manager.initialize()
        
        # Initialize LLM providers
        from llm_providers.provider_manager import LLMProviderManager
        llm_manager = LLMProviderManager()
        await llm_manager.initialize()
        
        logger.info("✅ All services initialized successfully")
        
    except Exception as e:
        logger.error(f"❌ Failed to initialize services: {e}")
        raise

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )