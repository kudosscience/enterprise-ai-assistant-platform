"""
Unit tests for core configuration module
"""

import pytest
import os
from unittest.mock import patch
from core.config import Settings


class TestSettings:
    """Test cases for Settings configuration class"""
    
    def test_default_settings(self):
        """Test default configuration values"""
        settings = Settings()
        
        assert settings.APP_NAME == "Enterprise AI Assistant Platform"
        assert settings.APP_VERSION == "1.0.0"
        assert settings.DEBUG is False
        assert settings.LOG_LEVEL == "INFO"
        assert settings.API_HOST == "0.0.0.0"
        assert settings.API_PORT == 8000
        
    def test_settings_from_environment(self):
        """Test configuration loading from environment variables"""
        with patch.dict(os.environ, {
            'DEBUG': 'True',
            'LOG_LEVEL': 'DEBUG',
            'API_PORT': '9000',
            'OPENAI_API_KEY': 'test_key_123'
        }):
            settings = Settings()
            
            assert settings.DEBUG is True
            assert settings.LOG_LEVEL == "DEBUG"
            assert settings.API_PORT == 9000
            assert settings.OPENAI_API_KEY == "test_key_123"
    
    def test_database_configuration(self):
        """Test database configuration settings"""
        settings = Settings()
        
        # Neo4j settings
        assert settings.NEO4J_URI == "bolt://localhost:7687"
        assert settings.NEO4J_USER == "neo4j"
        
        # ChromaDB settings
        assert settings.CHROMADB_HOST == "localhost"
        assert settings.CHROMADB_PORT == 8000
        
        # PostgreSQL settings
        assert settings.POSTGRES_HOST == "localhost"
        assert settings.POSTGRES_PORT == 5432
        assert settings.POSTGRES_DB == "enterprise_ai"
        assert settings.POSTGRES_USER == "postgres"
    
    def test_mlflow_configuration(self):
        """Test MLflow configuration settings"""
        settings = Settings()
        
        assert settings.MLFLOW_TRACKING_URI == "http://localhost:5000"
        assert settings.MLFLOW_EXPERIMENT_NAME == "enterprise-ai-assistant"
    
    def test_optional_api_keys(self):
        """Test that API keys are optional and default to None"""
        settings = Settings()
        
        assert settings.OPENAI_API_KEY is None
        assert settings.ANTHROPIC_API_KEY is None
        assert settings.GOOGLE_API_KEY is None
        assert settings.PINECONE_API_KEY is None
    
    def test_security_configuration(self):
        """Test security configuration"""
        settings = Settings()
        
        assert settings.SECRET_KEY == "your-secret-key-change-in-production"
        
    @patch.dict(os.environ, {
        'SECRET_KEY': 'custom_secret_key',
        'NEO4J_PASSWORD': 'secure_password'
    })
    def test_sensitive_settings_from_env(self):
        """Test sensitive settings can be loaded from environment"""
        settings = Settings()
        
        assert settings.SECRET_KEY == "custom_secret_key"
        assert settings.NEO4J_PASSWORD == "secure_password"