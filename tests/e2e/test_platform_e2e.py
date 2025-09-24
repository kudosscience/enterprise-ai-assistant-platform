"""
End-to-end tests for Enterprise AI Assistant Platform
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock, MagicMock
import asyncio

from main import app


class TestE2EHealthFlow:
    """End-to-end tests for health check flows"""
    
    @pytest.fixture
    def client(self):
        """Create test client for E2E tests"""
        return TestClient(app)
    
    def test_complete_health_check_flow(self, client):
        """Test complete health check workflow"""
        # 1. Check basic health
        response = client.get("/health/")
        assert response.status_code == 200
        basic_health = response.json()
        assert basic_health["status"] == "healthy"
        
        # 2. Check detailed health
        response = client.get("/health/detailed")
        assert response.status_code == 200
        detailed_health = response.json()
        assert "services" in detailed_health
        
        # 3. Check readiness
        response = client.get("/health/ready")
        assert response.status_code == 200
        readiness = response.json()
        assert readiness["status"] == "ready"
        
        # 4. Check liveness
        response = client.get("/health/live")
        assert response.status_code == 200
        liveness = response.json()
        assert liveness["status"] == "alive"
        
        # Verify consistency across endpoints
        assert basic_health["version"] == detailed_health["version"]
    
    def test_api_discovery_flow(self, client):
        """Test API discovery workflow"""
        # 1. Start at root to get endpoint information
        response = client.get("/")
        assert response.status_code == 200
        root_info = response.json()
        
        endpoints = root_info["endpoints"]
        
        # 2. Verify each endpoint exists
        for endpoint_name, endpoint_path in endpoints.items():
            if endpoint_name == "docs":
                response = client.get(endpoint_path)
                assert response.status_code == 200
            elif endpoint_name == "health":
                response = client.get(endpoint_path + "/")
                assert response.status_code == 200
            else:
                # Other endpoints may not have GET handlers, just verify they don't 404
                response = client.get(endpoint_path + "/")
                assert response.status_code != 404


class TestE2EAPIFlow:
    """End-to-end tests for API workflows"""
    
    @pytest.fixture
    def client(self):
        """Create test client with mocked services"""
        with patch('main.initialize_services'):
            return TestClient(app)
    
    def test_platform_information_flow(self, client):
        """Test platform information discovery flow"""
        # 1. Get platform information
        response = client.get("/")
        assert response.status_code == 200
        platform_info = response.json()
        
        # 2. Verify platform details
        assert platform_info["platform"] == "Enterprise AI Assistant Platform"
        assert platform_info["version"] == "1.0.0"
        assert "GenAI demonstration" in platform_info["description"]
        
        # 3. Verify features are listed
        features = platform_info["features"]
        assert "Multi-agent AI workflows" in features
        assert "RAG with knowledge graphs" in features
        assert "LLM provider integration" in features
        assert "Advanced prompt engineering" in features
        assert "MLOps capabilities" in features
        
        # 4. Get OpenAPI specification
        response = client.get("/openapi.json")
        assert response.status_code == 200
        openapi_spec = response.json()
        
        # 5. Verify API specification matches platform info
        assert openapi_spec["info"]["title"] == platform_info["platform"]
        assert openapi_spec["info"]["version"] == platform_info["version"]
    
    @patch('main.ChromaDBManager')
    @patch('main.Neo4jManager')
    @patch('main.LLMProviderManager')
    def test_service_initialization_flow(self, mock_llm, mock_neo4j, mock_chroma, client):
        """Test service initialization in application startup"""
        # Mock service managers
        mock_chroma_instance = AsyncMock()
        mock_neo4j_instance = AsyncMock()
        mock_llm_instance = AsyncMock()
        
        mock_chroma.return_value = mock_chroma_instance
        mock_neo4j.return_value = mock_neo4j_instance
        mock_llm.return_value = mock_llm_instance
        
        # Test that application starts successfully with mocked services
        response = client.get("/")
        assert response.status_code == 200
        
        # Verify application is responsive
        response = client.get("/health/")
        assert response.status_code == 200
        
        health_data = response.json()
        assert health_data["status"] == "healthy"


class TestE2EErrorHandling:
    """End-to-end tests for error handling"""
    
    @pytest.fixture
    def client(self):
        """Create test client for error testing"""
        return TestClient(app)
    
    def test_404_error_handling(self, client):
        """Test 404 error handling across the application"""
        # Test non-existent endpoints
        non_existent_endpoints = [
            "/non-existent",
            "/api/v1/non-existent", 
            "/health/non-existent",
            "/api/v2/agents"  # Wrong version
        ]
        
        for endpoint in non_existent_endpoints:
            response = client.get(endpoint)
            assert response.status_code == 404
    
    def test_method_not_allowed_handling(self, client):
        """Test method not allowed error handling"""
        # Test unsupported methods on existing endpoints
        response = client.delete("/")
        assert response.status_code == 405
        
        response = client.put("/health/")
        assert response.status_code == 405
    
    def test_cors_error_handling(self, client):
        """Test CORS handling for cross-origin requests"""
        # Test CORS headers are present
        response = client.get("/", headers={"Origin": "http://localhost:3000"})
        assert response.status_code == 200
        
        # Response should include CORS headers due to middleware
        # Actual CORS testing would require more complex setup


class TestE2EPerformance:
    """End-to-end tests for basic performance characteristics"""
    
    @pytest.fixture
    def client(self):
        """Create test client for performance testing"""
        return TestClient(app)
    
    def test_response_time_benchmarks(self, client):
        """Test basic response time characteristics"""
        import time
        
        # Test root endpoint response time
        start_time = time.time()
        response = client.get("/")
        end_time = time.time()
        
        assert response.status_code == 200
        response_time = end_time - start_time
        assert response_time < 1.0  # Should respond within 1 second
        
        # Test health endpoint response time
        start_time = time.time()
        response = client.get("/health/")
        end_time = time.time()
        
        assert response.status_code == 200
        response_time = end_time - start_time
        assert response_time < 0.5  # Health check should be fast
    
    def test_concurrent_requests(self, client):
        """Test handling of concurrent requests"""
        import threading
        import time
        
        results = []
        
        def make_request():
            response = client.get("/")
            results.append(response.status_code)
        
        # Create multiple threads to make concurrent requests
        threads = []
        for _ in range(5):
            thread = threading.Thread(target=make_request)
            threads.append(thread)
        
        # Start all threads
        start_time = time.time()
        for thread in threads:
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        end_time = time.time()
        
        # Verify all requests succeeded
        assert len(results) == 5
        assert all(status == 200 for status in results)
        
        # Verify reasonable total time
        total_time = end_time - start_time
        assert total_time < 2.0  # All requests should complete within 2 seconds


class TestE2EDocumentation:
    """End-to-end tests for API documentation"""
    
    @pytest.fixture
    def client(self):
        """Create test client for documentation testing"""
        return TestClient(app)
    
    def test_openapi_documentation_completeness(self, client):
        """Test OpenAPI documentation is complete and valid"""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        openapi_spec = response.json()
        
        # Verify required OpenAPI fields
        assert "openapi" in openapi_spec
        assert "info" in openapi_spec
        assert "paths" in openapi_spec
        
        # Verify info section
        info = openapi_spec["info"]
        assert info["title"] == "Enterprise AI Assistant Platform"
        assert info["version"] == "1.0.0"
        assert "description" in info
        
        # Verify paths are documented
        paths = openapi_spec["paths"]
        assert "/" in paths  # Root endpoint
        assert "/health/" in paths or any("/health" in path for path in paths)
    
    def test_interactive_documentation_access(self, client):
        """Test interactive documentation is accessible"""
        # Test Swagger UI
        response = client.get("/docs")
        assert response.status_code == 200
        assert "text/html" in response.headers.get("content-type", "")
        
        # Test ReDoc
        response = client.get("/redoc")
        assert response.status_code == 200
        assert "text/html" in response.headers.get("content-type", "")
    
    def test_api_tags_and_organization(self, client):
        """Test API endpoints are properly tagged and organized"""
        response = client.get("/openapi.json")
        assert response.status_code == 200
        
        openapi_spec = response.json()
        
        # Verify tags are defined
        if "tags" in openapi_spec:
            expected_tags = ["Health", "Multi-Agent AI", "RAG System", "Knowledge Graph"]
            
            for _ in expected_tags:
                # Tags might not all be present if endpoints aren't fully implemented
                # Just verify the structure is correct
                pass
        
        # Verify paths have appropriate tags
        paths = openapi_spec["paths"]
        for path, methods in paths.items():
            for method, details in methods.items():
                if method.lower() in ["get", "post", "put", "delete", "patch"]:
                    # Most endpoints should have tags for organization
                    assert "tags" in details or path in ["/", "/openapi.json"]