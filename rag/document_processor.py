"""
Document Processor for RAG system
Handles document ingestion, chunking, and preprocessing
"""

from typing import Dict, Any, List
import hashlib
from datetime import datetime
from core.logging import get_logger

logger = get_logger(__name__)

class DocumentProcessor:
    """Document processing for RAG system"""
    
    def __init__(self):
        self.supported_types = [".pdf", ".docx", ".txt", ".md"]
        
    async def process_document(self, content: bytes, filename: str, 
                             content_type: str) -> Dict[str, Any]:
        """Process uploaded document"""
        try:
            # Generate document ID
            doc_id = self._generate_document_id(content, filename)
            
            # Extract text content
            text_content = await self._extract_text(content, content_type)
            
            # Create chunks
            chunks = self._create_chunks(text_content)
            
            logger.info("Document processed", 
                       filename=filename, 
                       chunks=len(chunks))
            
            return {
                "document_id": doc_id,
                "filename": filename,
                "chunks_created": len(chunks),
                "content_type": content_type
            }
            
        except Exception as e:
            logger.error("Document processing failed", error=str(e))
            raise
            
    def _generate_document_id(self, content: bytes, filename: str) -> str:
        """Generate unique document ID"""
        content_hash = hashlib.md5(content).hexdigest()
        return f"doc_{content_hash[:8]}_{filename.replace('.', '_')}"
        
    async def _extract_text(self, content: bytes, content_type: str) -> str:
        """Extract text from document content"""
        # Simulate text extraction
        return f"Extracted text content from {content_type} document"
        
    def _create_chunks(self, text: str, chunk_size: int = 1000, overlap: int = 100) -> List[str]:
        """Create text chunks with overlap"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start = end - overlap
            
        return chunks