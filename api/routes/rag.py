"""
RAG (Retrieval Augmented Generation) system endpoints
"""

from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

from rag.rag_system import RAGSystem
from rag.vector_store import ChromaDBManager
from rag.document_processor import DocumentProcessor
from core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

class QueryRequest(BaseModel):
    """RAG query request model"""
    query: str
    context: Optional[str] = None
    top_k: int = 5
    filters: Optional[Dict[str, Any]] = {}

class QueryResponse(BaseModel):
    """RAG query response model"""
    query: str
    answer: str
    sources: List[Dict[str, Any]]
    confidence: float
    timestamp: datetime

class DocumentUploadResponse(BaseModel):
    """Document upload response model"""
    document_id: str
    filename: str
    status: str
    chunks_created: int
    timestamp: datetime

@router.post("/query", response_model=QueryResponse)
async def query_rag_system(request: QueryRequest):
    """Query the RAG system with semantic search"""
    try:
        logger.info("Processing RAG query", query=request.query)
        
        # Initialize RAG system
        rag_system = RAGSystem()
        
        # Execute query
        result = await rag_system.query(
            query=request.query,
            context=request.context,
            top_k=request.top_k,
            filters=request.filters
        )
        
        return QueryResponse(
            query=request.query,
            answer=result["answer"],
            sources=result["sources"],
            confidence=result["confidence"],
            timestamp=datetime.utcnow()
        )
        
    except Exception as e:
        logger.error("RAG query failed", query=request.query, error=str(e))
        raise HTTPException(status_code=500, detail=f"RAG query failed: {str(e)}")

@router.post("/documents/upload", response_model=DocumentUploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """Upload and process document for RAG system"""
    try:
        logger.info("Processing document upload", filename=file.filename)
        
        # Read file content
        content = await file.read()
        
        # Initialize document processor
        doc_processor = DocumentProcessor()
        
        # Process document
        result = await doc_processor.process_document(
            content=content,
            filename=file.filename,
            content_type=file.content_type
        )
        
        return DocumentUploadResponse(
            document_id=result["document_id"],
            filename=file.filename,
            status="processed",
            chunks_created=result["chunks_created"],
            timestamp=datetime.utcnow()
        )
        
    except Exception as e:
        logger.error("Document upload failed", filename=file.filename, error=str(e))
        raise HTTPException(status_code=500, detail=f"Document upload failed: {str(e)}")

@router.get("/documents")
async def list_documents():
    """List all processed documents"""
    try:
        # Initialize vector store
        vector_store = ChromaDBManager()
        
        # Get document list
        documents = await vector_store.list_documents()
        
        return {
            "documents": documents,
            "total_count": len(documents)
        }
        
    except Exception as e:
        logger.error("Failed to list documents", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to list documents: {str(e)}")

@router.delete("/documents/{document_id}")
async def delete_document(document_id: str):
    """Delete a document from the RAG system"""
    try:
        logger.info("Deleting document", document_id=document_id)
        
        # Initialize vector store
        vector_store = ChromaDBManager()
        
        # Delete document
        await vector_store.delete_document(document_id)
        
        return {
            "message": f"Document {document_id} deleted successfully",
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to delete document", document_id=document_id, error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to delete document: {str(e)}")

@router.post("/semantic-search")
async def semantic_search(request: QueryRequest):
    """Perform semantic search without generation"""
    try:
        logger.info("Performing semantic search", query=request.query)
        
        # Initialize vector store
        vector_store = ChromaDBManager()
        
        # Perform search
        results = await vector_store.similarity_search(
            query=request.query,
            top_k=request.top_k,
            filters=request.filters
        )
        
        return {
            "query": request.query,
            "results": results,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Semantic search failed", query=request.query, error=str(e))
        raise HTTPException(status_code=500, detail=f"Semantic search failed: {str(e)}")

@router.get("/collections")
async def list_collections():
    """List all vector store collections"""
    try:
        # Initialize vector store
        vector_store = ChromaDBManager()
        
        # Get collections
        collections = await vector_store.list_collections()
        
        return {
            "collections": collections,
            "total_count": len(collections)
        }
        
    except Exception as e:
        logger.error("Failed to list collections", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to list collections: {str(e)}")

@router.post("/collections/{collection_name}/query")
async def query_collection(collection_name: str, request: QueryRequest):
    """Query a specific collection"""
    try:
        logger.info("Querying collection", collection=collection_name, query=request.query)
        
        # Initialize vector store
        vector_store = ChromaDBManager()
        
        # Query specific collection
        results = await vector_store.query_collection(
            collection_name=collection_name,
            query=request.query,
            top_k=request.top_k,
            filters=request.filters
        )
        
        return {
            "collection": collection_name,
            "query": request.query,
            "results": results,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Collection query failed", collection=collection_name, error=str(e))
        raise HTTPException(status_code=500, detail=f"Collection query failed: {str(e)}")

@router.get("/stats")
async def get_rag_stats():
    """Get RAG system statistics"""
    try:
        # Initialize components
        vector_store = ChromaDBManager()
        rag_system = RAGSystem()
        
        # Get statistics
        stats = await rag_system.get_statistics()
        
        return {
            "statistics": stats,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to get RAG stats", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")