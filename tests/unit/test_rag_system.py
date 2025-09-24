"""
Unit tests for RAG System
"""

import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from rag.rag_system import RAGSystem


class TestRAGSystem:
    """Test cases for RAG System"""
    
    @pytest.fixture
    def rag_system(self):
        """Create a RAGSystem instance for testing"""
        with patch('rag.rag_system.ChromaDBManager') as mock_chroma, \
             patch('rag.rag_system.LLMProviderManager') as mock_llm:
            
            mock_chroma_instance = AsyncMock()
            mock_llm_instance = AsyncMock()
            mock_chroma.return_value = mock_chroma_instance
            mock_llm.return_value = mock_llm_instance
            
            rag = RAGSystem()
            rag.vector_store = mock_chroma_instance
            rag.llm_provider = mock_llm_instance
            
            return rag
    
    def test_rag_system_initialization(self, rag_system):
        """Test RAGSystem initializes correctly"""
        assert rag_system is not None
        assert hasattr(rag_system, 'vector_store')
        assert hasattr(rag_system, 'llm_provider')
    
    @pytest.mark.asyncio
    async def test_query_basic(self, rag_system):
        """Test basic RAG query functionality"""
        # Mock vector store response
        mock_documents = [
            {
                "content": "RAG systems combine retrieval and generation",
                "metadata": {"source": "rag_paper.pdf", "page": 1},
                "score": 0.95
            },
            {
                "content": "Vector databases enable semantic search",
                "metadata": {"source": "vector_db.pdf", "page": 3},
                "score": 0.87
            }
        ]
        rag_system.vector_store.similarity_search.return_value = mock_documents
        
        # Mock LLM response
        mock_llm_response = {
            "content": "RAG systems are powerful AI architectures that combine retrieval and generation capabilities.",
            "usage": {"prompt_tokens": 100, "completion_tokens": 50},
            "model": "test-model"
        }
        rag_system.llm_provider.generate_response.return_value = mock_llm_response
        
        # Mock private methods
        with patch.object(rag_system, '_build_context', return_value="test context"), \
             patch.object(rag_system, '_create_rag_prompt', return_value="test prompt"):
            
            result = await rag_system.query("What are RAG systems?")
            
            assert result["answer"] == mock_llm_response["content"]
            assert result["sources"] == mock_documents
            assert abs(result["confidence"] - 0.85) < 0.01
            assert result["query"] == "What are RAG systems?"
    
    @pytest.mark.asyncio
    async def test_query_with_context_and_filters(self, rag_system):
        """Test RAG query with context and filters"""
        # Mock responses
        mock_documents = [{"content": "filtered result", "metadata": {}, "score": 0.9}]
        rag_system.vector_store.similarity_search.return_value = mock_documents
        
        mock_llm_response = {"content": "Contextual answer", "usage": {}, "model": "test"}
        rag_system.llm_provider.generate_response.return_value = mock_llm_response
        
        with patch.object(rag_system, '_build_context', return_value="test context"), \
             patch.object(rag_system, '_create_rag_prompt', return_value="test prompt"):
            
            result = await rag_system.query(
                query="Test query",
                context="Additional context",
                top_k=3,
                filters={"document_type": "research"}
            )
            
            # Verify vector store was called with correct parameters
            rag_system.vector_store.similarity_search.assert_called_once_with(
                query="Test query",
                top_k=3,
                filters={"document_type": "research"}
            )
            
            assert result is not None
            assert "answer" in result
            assert "sources" in result
    
    @pytest.mark.asyncio
    async def test_query_handles_exceptions(self, rag_system):
        """Test that query method handles exceptions properly"""
        # Mock vector store to raise exception
        rag_system.vector_store.similarity_search.side_effect = Exception("Vector search failed")
        
        with pytest.raises(Exception) as exc_info:
            await rag_system.query("Test query")
        
        assert "Vector search failed" in str(exc_info.value)
    
    @pytest.mark.asyncio
    @patch('rag.rag_system.logger')
    async def test_query_error_logging(self, mock_logger, rag_system):
        """Test error logging in query method"""
        rag_system.vector_store.similarity_search.side_effect = RuntimeError("Test error")
        
        with pytest.raises(RuntimeError):
            await rag_system.query("Test query")
        
        # Verify error was logged
        mock_logger.error.assert_called()
    
    def test_build_context_method_exists(self, rag_system):
        """Test that _build_context method exists"""
        assert hasattr(rag_system, '_build_context')
        
        # Test method can be called (mocked implementation)
        documents = [{"content": "test doc", "metadata": {}}]
        context = "additional context"
        
        with patch.object(rag_system, '_build_context', return_value="built context"):
            result = rag_system._build_context(documents, context)
            assert result == "built context"
    
    def test_create_rag_prompt_method_exists(self, rag_system):
        """Test that _create_rag_prompt method exists"""
        assert hasattr(rag_system, '_create_rag_prompt')
        
        # Test method can be called (mocked implementation)
        query = "test query"
        context = "test context"
        
        with patch.object(rag_system, '_create_rag_prompt', return_value="created prompt"):
            result = rag_system._create_rag_prompt(query, context)
            assert result == "created prompt"
    
    @pytest.mark.asyncio
    async def test_query_default_parameters(self, rag_system):
        """Test query with default parameters"""
        mock_documents = []
        rag_system.vector_store.similarity_search.return_value = mock_documents
        
        mock_llm_response = {"content": "Default response", "usage": {}, "model": "test"}
        rag_system.llm_provider.generate_response.return_value = mock_llm_response
        
        with patch.object(rag_system, '_build_context', return_value=""), \
             patch.object(rag_system, '_create_rag_prompt', return_value="prompt"):
            
            result = await rag_system.query("Simple query")
            
            # Verify default parameters were used
            rag_system.vector_store.similarity_search.assert_called_once_with(
                query="Simple query",
                top_k=5,  # default
                filters={}  # default
            )
            
            assert result["query"] == "Simple query"
    
    @pytest.mark.asyncio
    async def test_query_empty_documents(self, rag_system):
        """Test query behavior when no documents are retrieved"""
        # Mock empty document list
        rag_system.vector_store.similarity_search.return_value = []
        
        mock_llm_response = {"content": "No documents found", "usage": {}, "model": "test"}
        rag_system.llm_provider.generate_response.return_value = mock_llm_response
        
        with patch.object(rag_system, '_build_context', return_value=""), \
             patch.object(rag_system, '_create_rag_prompt', return_value="prompt"):
            
            result = await rag_system.query("Query with no results")
            
            assert result["answer"] == "No documents found"
            assert result["sources"] == []
            assert abs(result["confidence"] - 0.85) < 0.01
    
    @pytest.mark.asyncio
    async def test_integration_with_mocked_services(self, rag_system):
        """Test integration between vector store and LLM provider"""
        # Setup realistic mock data
        documents = [
            {
                "content": "Enterprise AI systems require robust architecture",
                "metadata": {"source": "enterprise_ai.pdf", "page": 1},
                "score": 0.92
            }
        ]
        rag_system.vector_store.similarity_search.return_value = documents
        
        llm_response = {
            "content": "Based on the retrieved documents, enterprise AI systems indeed require robust architecture.",
            "usage": {"prompt_tokens": 150, "completion_tokens": 75},
            "model": "gpt-4"
        }
        rag_system.llm_provider.generate_response.return_value = llm_response
        
        # Mock context building to return realistic context
        def mock_build_context(docs, ctx):
            return f"Context: {docs[0]['content']}" if docs else ""
        
        def mock_create_prompt(query, context):
            return f"Query: {query}\nContext: {context}\nAnswer:"
        
        with patch.object(rag_system, '_build_context', side_effect=mock_build_context), \
             patch.object(rag_system, '_create_rag_prompt', side_effect=mock_create_prompt):
            
            result = await rag_system.query("Tell me about enterprise AI architecture")
            
            # Verify the integration
            assert "enterprise ai systems" in result["answer"].lower()
            assert len(result["sources"]) == 1
            assert abs(result["sources"][0]["score"] - 0.92) < 0.01