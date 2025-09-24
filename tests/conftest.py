"""
Test configuration and fixtures for Enterprise AI Assistant Platform
"""

import os
import sys
import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock
from typing import Generator, AsyncGenerator
from fastapi.testclient import TestClient

# Add the project root to Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from main import app
from core.config import Settings


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def test_settings():
    """Test settings with overrides for testing environment"""
    settings = Settings(
        DEBUG=True,
        LOG_LEVEL="DEBUG",
        # Override database settings to use test databases
        NEO4J_URI="bolt://localhost:7687",
        NEO4J_PASSWORD="test_password",
        CHROMADB_HOST="localhost",
        CHROMADB_PORT=8001,  # Different port for testing
        POSTGRES_DB="test_enterprise_ai",
        # Use test API keys
        OPENAI_API_KEY="test_openai_key",
        ANTHROPIC_API_KEY="test_anthropic_key",
        GOOGLE_API_KEY="test_google_key",
    )
    return settings


@pytest.fixture
def client():
    """FastAPI test client"""
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def mock_llm_provider():
    """Mock LLM provider for testing"""
    mock = AsyncMock()
    mock.generate_response.return_value = {
        "content": "Test response from LLM",
        "usage": {"prompt_tokens": 10, "completion_tokens": 20},
        "model": "test-model"
    }
    return mock


@pytest.fixture
def mock_vector_store():
    """Mock vector store for testing"""
    mock = AsyncMock()
    mock.add_documents.return_value = True
    mock.similarity_search.return_value = [
        {
            "content": "Test document content",
            "metadata": {"source": "test.pdf", "page": 1},
            "score": 0.95
        }
    ]
    return mock


@pytest.fixture
def mock_neo4j_manager():
    """Mock Neo4j manager for testing"""
    mock = AsyncMock()
    mock.create_node.return_value = {"id": "test_node_id"}
    mock.create_relationship.return_value = {"id": "test_rel_id"}
    mock.query.return_value = [{"node": {"name": "Test Node"}}]
    return mock


@pytest.fixture
def sample_document():
    """Sample document for testing"""
    return {
        "content": "This is a test document about artificial intelligence and machine learning.",
        "metadata": {
            "source": "test_document.pdf",
            "title": "AI Test Document",
            "author": "Test Author",
            "created_at": "2024-01-01T00:00:00Z"
        }
    }


@pytest.fixture
def sample_agent_task():
    """Sample agent task for testing"""
    return {
        "task": "Analyze the current trends in artificial intelligence",
        "context": "Focus on enterprise applications and GenAI developments",
        "parameters": {
            "depth": "comprehensive",
            "timeframe": "last_6_months",
            "sources": ["academic", "industry"]
        }
    }


@pytest.fixture
def sample_rag_query():
    """Sample RAG query for testing"""
    return {
        "query": "What are the benefits of using knowledge graphs in AI systems?",
        "filters": {"document_type": "research_paper"},
        "top_k": 5
    }


class AsyncContextManagerMock:
    """Helper class for mocking async context managers"""
    
    def __init__(self, return_value=None):
        self.return_value = return_value
    
    async def __aenter__(self):
        return self.return_value
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        # No cleanup needed for mock context manager
        pass


@pytest.fixture
def mock_async_context():
    """Mock async context manager"""
    return AsyncContextManagerMock