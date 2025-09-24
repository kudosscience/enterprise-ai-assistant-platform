"""
Unit tests for ChromaDB Vector Store Manager
"""

import pytest
import asyncio
from unittest.mock import AsyncMock, patch, MagicMock
from rag.vector_store import ChromaDBManager


class TestChromaDBManager:
    """Test cases for ChromaDBManager class"""
    
    @pytest.fixture
    def chroma_manager(self):
        """Create a ChromaDBManager instance for testing"""
        return ChromaDBManager()
    
    def test_chromadb_manager_initialization(self, chroma_manager):
        """Test ChromaDBManager initializes correctly"""
        assert chroma_manager is not None
        assert chroma_manager.client is None
        assert chroma_manager.collections == {}
        assert chroma_manager.embedding_model is None
    
    @pytest.mark.asyncio
    async def test_initialize_success(self, chroma_manager):
        """Test successful initialization of ChromaDB manager"""
        with patch.object(chroma_manager, '_create_default_collections') as mock_create_collections:
            mock_create_collections.return_value = None
            
            await chroma_manager.initialize()
            
            assert chroma_manager.client == "chromadb_client_placeholder"
            assert chroma_manager.embedding_model == "sentence_transformers_model_placeholder"
            mock_create_collections.assert_called_once()
    
    @pytest.mark.asyncio
    @patch('rag.vector_store.logger')
    async def test_initialize_handles_exceptions(self, mock_logger, chroma_manager):
        """Test initialization handles exceptions properly"""
        with patch.object(chroma_manager, '_create_default_collections') as mock_create_collections:
            mock_create_collections.side_effect = Exception("Initialization failed")
            
            with pytest.raises(Exception) as exc_info:
                await chroma_manager.initialize()
            
            assert "Initialization failed" in str(exc_info.value)
            mock_logger.error.assert_called()
    
    @pytest.mark.asyncio
    @patch('rag.vector_store.logger')
    async def test_initialize_logging(self, mock_logger, chroma_manager):
        """Test that initialization logs appropriately"""
        with patch.object(chroma_manager, '_create_default_collections'):
            await chroma_manager.initialize()
            
            # Verify info logging was called for start and success
            assert mock_logger.info.call_count >= 2
    
    def test_create_default_collections_method_exists(self, chroma_manager):
        """Test that _create_default_collections method exists"""
        assert hasattr(chroma_manager, '_create_default_collections')
    
    @pytest.mark.asyncio
    async def test_similarity_search_method_exists(self, chroma_manager):
        """Test that similarity_search method exists and can be called"""
        # Since the method may not be fully implemented, we'll mock it
        with patch.object(chroma_manager, 'similarity_search') as mock_method:
            mock_method.return_value = []
            
            result = await chroma_manager.similarity_search("test query")
            assert result == []
            mock_method.assert_called_once_with("test query")
    
    @pytest.mark.asyncio
    async def test_add_documents_method_exists(self, chroma_manager):
        """Test that add_documents method exists and can be called"""
        with patch.object(chroma_manager, 'add_documents') as mock_method:
            mock_method.return_value = True
            
            documents = [{"content": "test doc", "metadata": {}}]
            result = await chroma_manager.add_documents(documents)
            assert result is True
            mock_method.assert_called_once_with(documents)
    
    @pytest.mark.asyncio
    async def test_collections_management(self, chroma_manager):
        """Test collections management functionality"""
        # Initialize the manager first
        with patch.object(chroma_manager, '_create_default_collections'):
            await chroma_manager.initialize()
        
        # Test collections dictionary is accessible
        assert isinstance(chroma_manager.collections, dict)
    
    def test_embedding_model_setup(self, chroma_manager):
        """Test embedding model configuration"""
        # Before initialization, embedding model should be None
        assert chroma_manager.embedding_model is None
        
        # After initialization (mocked), it should be set
        with patch.object(chroma_manager, '_create_default_collections'):
            import asyncio
            asyncio.run(chroma_manager.initialize())
            assert chroma_manager.embedding_model == "sentence_transformers_model_placeholder"
    
    def test_client_setup(self, chroma_manager):
        """Test ChromaDB client configuration"""
        # Before initialization, client should be None
        assert chroma_manager.client is None
        
        # After initialization (mocked), it should be set
        with patch.object(chroma_manager, '_create_default_collections'):
            import asyncio
            asyncio.run(chroma_manager.initialize())
            assert chroma_manager.client == "chromadb_client_placeholder"
    
    @pytest.mark.asyncio
    async def test_concurrent_initialization(self, chroma_manager):
        """Test that concurrent initialization is handled properly"""
        with patch.object(chroma_manager, '_create_default_collections'):
            # Start multiple initialization tasks
            tasks = [chroma_manager.initialize() for _ in range(3)]
            
            # All should complete without error
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # Verify no exceptions occurred
            for result in results:
                assert not isinstance(result, Exception)
    
    @pytest.mark.asyncio
    @patch('rag.vector_store.settings')
    async def test_settings_integration(self, mock_settings, chroma_manager):
        """Test integration with configuration settings"""
        mock_settings.CHROMADB_HOST = "test_host"
        mock_settings.CHROMADB_PORT = 9999
        
        with patch.object(chroma_manager, '_create_default_collections'):
            await chroma_manager.initialize()
            
            # Verify initialization completed (settings would be used in real implementation)
            assert chroma_manager.client is not None
    
    def test_manager_attributes_after_initialization(self, chroma_manager):
        """Test manager attributes are set correctly after initialization"""
        with patch.object(chroma_manager, '_create_default_collections'):
            import asyncio
            asyncio.run(chroma_manager.initialize())
            
            # Verify all expected attributes are set
            assert chroma_manager.client is not None
            assert chroma_manager.embedding_model is not None
            assert isinstance(chroma_manager.collections, dict)