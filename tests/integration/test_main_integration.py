"""
Integration tests for FastAPI application
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
import asyncio

from main import app


class TestMainApplicationIntegration:
    """Integration tests for the main FastAPI application"""
    
    @pytest.fixture
    def client(self):
        """Create test client for the main application"""
        return TestClient(app)
    
    def test_root_endpoint(self, client):
        """Test the root endpoint returns platform information"""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["platform"] == "Enterprise AI Assistant Platform"
        assert data["version"] == "1.0.0"
        assert "description" in data
        assert "features" in data
        assert "endpoints" in data
        
        # Check features list
        features = data["features"]
        expected_features = [
            "Multi-agent AI workflows",
            "RAG with knowledge graphs", 
            "LLM provider integration",
            "Advanced prompt engineering",
            "MLOps capabilities"
        ]
        for feature in expected_features:
            assert feature in features
        
        # Check endpoints configuration
        endpoints = data["endpoints"]
        assert endpoints["docs"] == "/docs"
        assert endpoints["health"] == "/health"
        assert endpoints["agents"] == "/api/v1/agents"
        assert endpoints["rag"] == "/api/v1/rag"
        assert endpoints["knowledge_graph"] == "/api/v1/kg"
    
    def test_health_endpoint_integration(self, client):
        """Test health endpoint is accessible through main app"""
        response = client.get("/health/")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["status"] == "healthy"
        assert "timestamp" in data
        assert "version" in data
    
    def test_detailed_health_endpoint_integration(self, client):
        """Test detailed health endpoint integration"""
        response = client.get("/health/detailed")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "status" in data
        assert "services" in data
        assert "system_info" in data
    
    def test_cors_middleware_configuration(self, client):
        """Test CORS middleware is properly configured"""
        # Test preflight request
        response = client.options("/", headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Content-Type"
        })
        
        # Should not return 404 or 405 for OPTIONS request
        assert response.status_code in [200, 204]
    
    def test_api_documentation_endpoints(self, client):
        """Test that API documentation endpoints are accessible"""
        # Test OpenAPI docs
        response = client.get("/docs")
        assert response.status_code == 200
        
        # Test ReDoc
        response = client.get("/redoc")
        assert response.status_code == 200
        
        # Test OpenAPI JSON
        response = client.get("/openapi.json")
        assert response.status_code == 200
        data = response.json()
        assert data["info"]["title"] == "Enterprise AI Assistant Platform"
    
    def test_router_inclusion(self, client):
        """Test that all routers are properly included"""
        # Test agents endpoint exists (should return 404 or method not allowed, not 404 for route)
        response = client.get("/api/v1/agents/")
        # The endpoint exists but may not have a GET handler, so we check it's not a 404
        assert response.status_code != 404
        
        # Test RAG endpoint exists  
        response = client.get("/api/v1/rag/")
        assert response.status_code != 404
        
        # Test knowledge graph endpoint exists
        response = client.get("/api/v1/kg/")
        assert response.status_code != 404
    
    @patch('main.initialize_services')
    def test_application_startup_integration(self, mock_init_services):
        """Test application startup process"""
        mock_init_services.return_value = asyncio.Future()
        mock_init_services.return_value.set_result(None)
        
        # Create new client to trigger startup
        with TestClient(app) as client:
            response = client.get("/")
            assert response.status_code == 200
    
    def test_application_metadata(self, client):
        """Test application metadata is correctly set"""
        response = client.get("/openapi.json")
        
        assert response.status_code == 200
        openapi_spec = response.json()
        
        assert openapi_spec["info"]["title"] == "Enterprise AI Assistant Platform"
        assert openapi_spec["info"]["description"] == "Comprehensive GenAI platform demonstrating enterprise-level AI capabilities"
        assert openapi_spec["info"]["version"] == "1.0.0"
    
    def test_error_handling_integration(self, client):
        """Test application-level error handling"""
        # Test non-existent endpoint
        response = client.get("/non-existent-endpoint")
        assert response.status_code == 404
        
        # Test invalid method on existing endpoint
        response = client.delete("/")
        assert response.status_code == 405


class TestServiceInitializationIntegration:
    """Integration tests for service initialization"""
    
    @pytest.mark.asyncio
    @patch('main.ChromaDBManager')
    @patch('main.Neo4jManager') 
    @patch('main.LLMProviderManager')
    async def test_initialize_services_success(self, mock_llm_manager, mock_neo4j_manager, mock_chroma_manager):
        """Test successful service initialization"""
        # Mock managers
        mock_chroma_instance = AsyncMock()
        mock_neo4j_instance = AsyncMock()
        mock_llm_instance = AsyncMock()
        
        mock_chroma_manager.return_value = mock_chroma_instance
        mock_neo4j_manager.return_value = mock_neo4j_instance
        mock_llm_manager.return_value = mock_llm_instance
        
        # Import and run initialize_services
        from main import initialize_services
        
        # Should not raise any exceptions
        await initialize_services()
        
        # Verify all managers were initialized
        mock_chroma_instance.initialize.assert_called_once()
        mock_neo4j_instance.initialize.assert_called_once()
        mock_llm_instance.initialize.assert_called_once()
    
    @pytest.mark.asyncio
    @patch('main.ChromaDBManager')
    @patch('main.logger')
    async def test_initialize_services_failure(self, mock_logger, mock_chroma_manager):
        """Test service initialization failure handling"""
        # Mock ChromaDB manager to raise exception
        mock_chroma_instance = AsyncMock()
        mock_chroma_instance.initialize.side_effect = Exception("Database connection failed")
        mock_chroma_manager.return_value = mock_chroma_instance
        
        from main import initialize_services
        
        with pytest.raises(Exception, match="Database connection failed"):
            await initialize_services()
        
        # Verify error was logged
        mock_logger.error.assert_called()
    
    @pytest.mark.asyncio
    @patch('main.logger')
    async def test_initialize_services_logging(self, mock_logger):
        """Test that service initialization logs appropriately"""
        with patch('main.ChromaDBManager') as mock_chroma, \
             patch('main.Neo4jManager') as mock_neo4j, \
             patch('main.LLMProviderManager') as mock_llm:
            
            # Mock successful initialization
            for mock_manager in [mock_chroma, mock_neo4j, mock_llm]:
                mock_instance = AsyncMock()
                mock_manager.return_value = mock_instance
            
            from main import initialize_services
            await initialize_services()
            
            # Verify logging calls
            assert mock_logger.info.call_count >= 2  # At least start and success messages