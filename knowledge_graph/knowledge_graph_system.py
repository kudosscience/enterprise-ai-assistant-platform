"""
Knowledge Graph System for enterprise knowledge management
Demonstrates graph database capabilities for Accenture GenAI role
"""

from typing import Dict, Any, List, Optional, Tuple
import json
from datetime import datetime
from core.logging import get_logger

logger = get_logger(__name__)

class KnowledgeGraphSystem:
    """
    Enterprise Knowledge Graph System
    Manages entities, relationships, and knowledge discovery
    """
    
    def __init__(self):
        self.entities = {}  # Simulated entity storage
        self.relationships = []  # Simulated relationship storage
        self.entity_counter = 0
        
    async def add_entity(self, entity_type: str, properties: Dict[str, Any]) -> str:
        """Add new entity to knowledge graph"""
        try:
            entity_id = f"{entity_type}_{self.entity_counter}"
            self.entity_counter += 1
            
            entity = {
                "id": entity_id,
                "type": entity_type,
                "properties": properties,
                "created_at": datetime.utcnow().isoformat(),
                "updated_at": datetime.utcnow().isoformat()
            }
            
            self.entities[entity_id] = entity
            logger.info("Added entity to knowledge graph", entity_id=entity_id, entity_type=entity_type)
            
            return entity_id
            
        except Exception as e:
            logger.error("Failed to add entity", error=str(e))
            raise
            
    async def add_relationship(self, source_id: str, target_id: str, 
                              relationship_type: str, properties: Dict[str, Any] = None) -> str:
        """Add relationship between entities"""
        try:
            rel_id = f"rel_{len(self.relationships)}"
            
            relationship = {
                "id": rel_id,
                "source_id": source_id,
                "target_id": target_id,
                "type": relationship_type,
                "properties": properties or {},
                "created_at": datetime.utcnow().isoformat()
            }
            
            self.relationships.append(relationship)
            logger.info("Added relationship", rel_id=rel_id, relationship_type=relationship_type)
            
            return rel_id
            
        except Exception as e:
            logger.error("Failed to add relationship", error=str(e))
            raise
            
    async def query_entities(self, entity_type: Optional[str] = None, 
                            filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Query entities by type and filters"""
        try:
            results = []
            
            for entity in self.entities.values():
                # Filter by type
                if entity_type and entity["type"] != entity_type:
                    continue
                    
                # Apply property filters
                if filters:
                    match = True
                    for key, value in filters.items():
                        if key not in entity["properties"] or entity["properties"][key] != value:
                            match = False
                            break
                    if not match:
                        continue
                        
                results.append(entity)
                
            logger.info("Queried entities", count=len(results), entity_type=entity_type)
            return results
            
        except Exception as e:
            logger.error("Failed to query entities", error=str(e))
            raise
            
    async def find_path(self, source_id: str, target_id: str, 
                       max_depth: int = 3) -> List[Dict[str, Any]]:
        """Find shortest path between two entities"""
        try:
            # Simple BFS pathfinding simulation
            visited = set()
            queue = [(source_id, [])]
            
            while queue:
                current_id, path = queue.pop(0)
                
                if current_id == target_id:
                    return path
                    
                if current_id in visited or len(path) >= max_depth:
                    continue
                    
                visited.add(current_id)
                
                # Find connected entities
                for rel in self.relationships:
                    next_id = None
                    if rel["source_id"] == current_id:
                        next_id = rel["target_id"]
                    elif rel["target_id"] == current_id:
                        next_id = rel["source_id"]
                        
                    if next_id and next_id not in visited:
                        queue.append((next_id, path + [rel]))
                        
            return []  # No path found
            
        except Exception as e:
            logger.error("Failed to find path", error=str(e))
            raise
            
    async def get_neighbors(self, entity_id: str, 
                           relationship_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get neighboring entities"""
        try:
            neighbors = []
            
            for rel in self.relationships:
                if relationship_type and rel["type"] != relationship_type:
                    continue
                    
                neighbor_id = None
                if rel["source_id"] == entity_id:
                    neighbor_id = rel["target_id"]
                elif rel["target_id"] == entity_id:
                    neighbor_id = rel["source_id"]
                    
                if neighbor_id and neighbor_id in self.entities:
                    neighbor_data = {
                        "entity": self.entities[neighbor_id],
                        "relationship": rel
                    }
                    neighbors.append(neighbor_data)
                    
            logger.info("Found neighbors", entity_id=entity_id, count=len(neighbors))
            return neighbors
            
        except Exception as e:
            logger.error("Failed to get neighbors", error=str(e))
            raise
            
    async def analyze_patterns(self) -> Dict[str, Any]:
        """Analyze knowledge graph patterns and insights"""
        try:
            # Entity statistics
            entity_types = {}
            for entity in self.entities.values():
                entity_type = entity["type"]
                entity_types[entity_type] = entity_types.get(entity_type, 0) + 1
                
            # Relationship statistics
            relationship_types = {}
            for rel in self.relationships:
                rel_type = rel["type"]
                relationship_types[rel_type] = relationship_types.get(rel_type, 0) + 1
                
            # Find most connected entities
            connection_counts = {}
            for rel in self.relationships:
                for entity_id in [rel["source_id"], rel["target_id"]]:
                    connection_counts[entity_id] = connection_counts.get(entity_id, 0) + 1
                    
            most_connected = sorted(connection_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            
            analysis = {
                "summary": {
                    "total_entities": len(self.entities),
                    "total_relationships": len(self.relationships),
                    "entity_types": len(entity_types),
                    "relationship_types": len(relationship_types)
                },
                "entity_distribution": entity_types,
                "relationship_distribution": relationship_types,
                "most_connected_entities": [
                    {
                        "entity_id": entity_id,
                        "entity_name": self.entities[entity_id]["properties"].get("name", entity_id),
                        "connection_count": count
                    }
                    for entity_id, count in most_connected if entity_id in self.entities
                ],
                "insights": [
                    f"Most common entity type: {max(entity_types.items(), key=lambda x: x[1])[0] if entity_types else 'None'}",
                    f"Most common relationship: {max(relationship_types.items(), key=lambda x: x[1])[0] if relationship_types else 'None'}",
                    f"Average connections per entity: {len(self.relationships) * 2 / len(self.entities) if self.entities else 0:.1f}"
                ]
            }
            
            logger.info("Generated knowledge graph analysis", 
                       entities=len(self.entities), relationships=len(self.relationships))
            return analysis
            
        except Exception as e:
            logger.error("Failed to analyze patterns", error=str(e))
            raise
            
    async def export_graph(self) -> Dict[str, Any]:
        """Export complete graph structure"""
        try:
            return {
                "entities": list(self.entities.values()),
                "relationships": self.relationships,
                "metadata": {
                    "export_time": datetime.utcnow().isoformat(),
                    "entity_count": len(self.entities),
                    "relationship_count": len(self.relationships)
                }
            }
            
        except Exception as e:
            logger.error("Failed to export graph", error=str(e))
            raise
            
    async def populate_demo_data(self):
        """Populate with demonstration data"""
        try:
            # Add sample entities
            company_id = await self.add_entity("Company", {
                "name": "Accenture",
                "industry": "Consulting",
                "size": "Large Enterprise"
            })
            
            person_id = await self.add_entity("Person", {
                "name": "Data Scientist",
                "role": "GenAI Practitioner",
                "skills": ["Machine Learning", "LLM", "Python", "MLOps"]
            })
            
            project_id = await self.add_entity("Project", {
                "name": "Enterprise AI Platform",
                "status": "Active",
                "technologies": ["FastAPI", "LangChain", "Neo4j"]
            })
            
            skill_id = await self.add_entity("Skill", {
                "name": "Multi-Agent Systems",
                "category": "AI/ML",
                "proficiency": "Expert"
            })
            
            # Add relationships
            await self.add_relationship(person_id, company_id, "WORKS_FOR", {
                "start_date": "2024-01-01",
                "position": "Senior Data Scientist"
            })
            
            await self.add_relationship(person_id, project_id, "LEADS", {
                "responsibility": "Technical Architecture",
                "start_date": "2024-01-15"
            })
            
            await self.add_relationship(person_id, skill_id, "HAS_SKILL", {
                "proficiency_level": "Expert",
                "years_experience": 5
            })
            
            logger.info("Populated demo data successfully")
            
        except Exception as e:
            logger.error("Failed to populate demo data", error=str(e))
            raise