"""
Knowledge Graph endpoints using Neo4j
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

from knowledge_graph.neo4j_manager import Neo4jManager
from knowledge_graph.knowledge_graph_system import KnowledgeGraphSystem
from core.logging import get_logger

router = APIRouter()
logger = get_logger(__name__)

class EntityRequest(BaseModel):
    """Entity creation request model"""
    label: str
    properties: Dict[str, Any]

class RelationshipRequest(BaseModel):
    """Relationship creation request model"""
    from_entity: str
    to_entity: str
    relationship_type: str
    properties: Optional[Dict[str, Any]] = {}

class GraphQueryRequest(BaseModel):
    """Graph query request model"""
    query: str
    parameters: Optional[Dict[str, Any]] = {}

class GraphQueryResponse(BaseModel):
    """Graph query response model"""
    query: str
    results: List[Dict[str, Any]]
    count: int
    timestamp: datetime

@router.post("/entities")
async def create_entity(request: EntityRequest):
    """Create a new entity in the knowledge graph"""
    try:
        logger.info("Creating entity", label=request.label)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Create entity
        entity = await neo4j_manager.create_entity(
            label=request.label,
            properties=request.properties
        )
        
        return {
            "entity": entity,
            "message": "Entity created successfully",
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to create entity", label=request.label, error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to create entity: {str(e)}")

@router.post("/relationships")
async def create_relationship(request: RelationshipRequest):
    """Create a relationship between entities"""
    try:
        logger.info("Creating relationship", 
                   from_entity=request.from_entity, 
                   to_entity=request.to_entity,
                   type=request.relationship_type)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Create relationship
        relationship = await neo4j_manager.create_relationship(
            from_entity=request.from_entity,
            to_entity=request.to_entity,
            relationship_type=request.relationship_type,
            properties=request.properties
        )
        
        return {
            "relationship": relationship,
            "message": "Relationship created successfully",
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to create relationship", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to create relationship: {str(e)}")

@router.post("/query", response_model=GraphQueryResponse)
async def query_graph(request: GraphQueryRequest):
    """Execute Cypher query on the knowledge graph"""
    try:
        logger.info("Executing graph query", query=request.query)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Execute query
        results = await neo4j_manager.execute_query(
            query=request.query,
            parameters=request.parameters
        )
        
        return GraphQueryResponse(
            query=request.query,
            results=results,
            count=len(results),
            timestamp=datetime.utcnow()
        )
        
    except Exception as e:
        logger.error("Graph query failed", query=request.query, error=str(e))
        raise HTTPException(status_code=500, detail=f"Graph query failed: {str(e)}")

@router.get("/entities/{label}")
async def get_entities_by_label(label: str, limit: int = 100):
    """Get entities by label"""
    try:
        logger.info("Getting entities by label", label=label)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Get entities
        entities = await neo4j_manager.get_entities_by_label(label, limit)
        
        return {
            "label": label,
            "entities": entities,
            "count": len(entities),
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to get entities", label=label, error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get entities: {str(e)}")

@router.get("/relationships/{relationship_type}")
async def get_relationships_by_type(relationship_type: str, limit: int = 100):
    """Get relationships by type"""
    try:
        logger.info("Getting relationships by type", type=relationship_type)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Get relationships
        relationships = await neo4j_manager.get_relationships_by_type(relationship_type, limit)
        
        return {
            "relationship_type": relationship_type,
            "relationships": relationships,
            "count": len(relationships),
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to get relationships", type=relationship_type, error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get relationships: {str(e)}")

@router.post("/extract-entities")
async def extract_entities(text: str):
    """Extract entities from text and add to knowledge graph"""
    try:
        logger.info("Extracting entities from text")
        
        # Initialize knowledge graph system
        kg_system = KnowledgeGraphSystem()
        
        # For demonstration, create sample entities from text analysis
        # In production, this would use NLP libraries to extract entities
        words = text.split()
        entities = []
        entities_created = 0
        
        # Create sample entities (simplified)
        if len(words) > 5:
            entity_id = await kg_system.add_entity("Document", {
                "content": text[:100] + "..." if len(text) > 100 else text,
                "word_count": len(words)
            })
            entities.append({"id": entity_id, "type": "Document"})
            entities_created += 1
        
        result = {"entities_created": entities_created, "relationships_created": 0}
        
        return {
            "entities_extracted": len(entities),
            "entities_created": result["entities_created"],
            "relationships_created": result["relationships_created"],
            "entities": entities,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Entity extraction failed", error=str(e))
        raise HTTPException(status_code=500, detail=f"Entity extraction failed: {str(e)}")

@router.get("/schema")
async def get_graph_schema():
    """Get knowledge graph schema"""
    try:
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Get schema
        schema = await neo4j_manager.get_schema()
        
        return {
            "schema": schema,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to get schema", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get schema: {str(e)}")

@router.get("/stats")
async def get_graph_stats():
    """Get knowledge graph statistics"""
    try:
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Get statistics
        stats = await neo4j_manager.get_statistics()
        
        return {
            "statistics": stats,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to get graph stats", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")

@router.delete("/clear")
async def clear_graph():
    """Clear all data from knowledge graph (use with caution)"""
    try:
        logger.warning("Clearing knowledge graph")
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Clear graph
        result = await neo4j_manager.clear_graph()
        
        return {
            "message": "Knowledge graph cleared successfully",
            "deleted_nodes": result["deleted_nodes"],
            "deleted_relationships": result["deleted_relationships"],
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Failed to clear graph", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to clear graph: {str(e)}")

@router.get("/path/{from_entity}/{to_entity}")
async def find_path(from_entity: str, to_entity: str, max_depth: int = 5):
    """Find shortest path between two entities"""
    try:
        logger.info("Finding path", from_entity=from_entity, to_entity=to_entity)
        
        # Initialize Neo4j manager
        neo4j_manager = Neo4jManager()
        
        # Find path
        path = await neo4j_manager.find_shortest_path(from_entity, to_entity, max_depth)
        
        return {
            "from_entity": from_entity,
            "to_entity": to_entity,
            "path": path,
            "path_length": len(path) if path else 0,
            "timestamp": datetime.utcnow()
        }
        
    except Exception as e:
        logger.error("Path finding failed", error=str(e))
        raise HTTPException(status_code=500, detail=f"Path finding failed: {str(e)}")