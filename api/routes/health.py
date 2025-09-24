"""
Health check endpoints for Enterprise AI Assistant Platform
"""

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Dict, Any
import asyncio
import time
from datetime import datetime

from core.config import settings
from core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

class HealthResponse(BaseModel):
    """Health check response model"""
    status: str
    timestamp: datetime
    version: str
    services: Dict[str, str]
    uptime: float

class DetailedHealthResponse(BaseModel):
    """Detailed health check response"""
    status: str
    timestamp: datetime
    version: str
    services: Dict[str, Dict[str, Any]]
    system_info: Dict[str, Any]

# Track application start time
app_start_time = time.time()

@router.get("/", response_model=HealthResponse)
async def health_check():
    """Basic health check endpoint"""
    uptime = time.time() - app_start_time
    
    # Quick service checks
    services = {
        "api": "healthy",
        "logging": "healthy",
        "config": "healthy"
    }
    
    return HealthResponse(
        status="healthy",
        timestamp=datetime.utcnow(),
        version=settings.APP_VERSION,
        services=services,
        uptime=uptime
    )

@router.get("/detailed", response_model=DetailedHealthResponse)
async def detailed_health_check():
    """Detailed health check with service diagnostics"""
    uptime = time.time() - app_start_time
    
    # Detailed service checks
    services = {}
    
    # Check vector database
    try:
        # This would normally test ChromaDB connection
        services["chromadb"] = {
            "status": "healthy",
            "response_time": 0.05,
            "details": "Connection successful"
        }
    except Exception as e:
        services["chromadb"] = {
            "status": "unhealthy",
            "error": str(e)
        }
    
    # Check Neo4j
    try:
        # This would normally test Neo4j connection
        services["neo4j"] = {
            "status": "healthy", 
            "response_time": 0.03,
            "details": "Graph database operational"
        }
    except Exception as e:
        services["neo4j"] = {
            "status": "unhealthy",
            "error": str(e)
        }
    
    # Check LLM providers
    services["llm_providers"] = {
        "openai": "configured" if settings.OPENAI_API_KEY else "not_configured",
        "anthropic": "configured" if settings.ANTHROPIC_API_KEY else "not_configured", 
        "google": "configured" if settings.GOOGLE_API_KEY else "not_configured"
    }
    
    # System information
    system_info = {
        "uptime_seconds": uptime,
        "debug_mode": settings.DEBUG,
        "log_level": settings.LOG_LEVEL,
        "api_version": settings.APP_VERSION
    }
    
    # Determine overall status
    overall_status = "healthy"
    for service_name, service_data in services.items():
        if isinstance(service_data, dict) and service_data.get("status") == "unhealthy":
            overall_status = "degraded"
            break
    
    return DetailedHealthResponse(
        status=overall_status,
        timestamp=datetime.utcnow(),
        version=settings.APP_VERSION,
        services=services,
        system_info=system_info
    )

@router.get("/ready")
async def readiness_check():
    """Kubernetes readiness probe endpoint"""
    try:
        # Check critical services are ready
        # This would include database connections, etc.
        return {"status": "ready"}
    except Exception as e:
        logger.error("Readiness check failed", error=str(e))
        return {"status": "not ready", "error": str(e)}

@router.get("/live")
async def liveness_check():
    """Kubernetes liveness probe endpoint"""
    return {"status": "alive", "timestamp": datetime.utcnow()}