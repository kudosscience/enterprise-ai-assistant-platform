# API Reference Guide

## Overview

The Enterprise AI Assistant Platform provides RESTful APIs for interacting with multi-agent AI systems, RAG capabilities, and knowledge graph operations.

## Base URL

```
http://localhost:8000
```

## Authentication

Currently, the API does not require authentication. In production, implement proper authentication mechanisms.

## Common Response Format

All API responses follow a consistent format:

```json
{
  "status": "success|error",
  "data": {},
  "message": "Human readable message",
  "timestamp": "2024-01-01T00:00:00Z",
  "request_id": "unique-request-id"
}
```

## Health Check Endpoints

### GET /health

Returns the overall health status of the platform.

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00Z",
  "services": {
    "neo4j": "healthy",
    "chromadb": "healthy", 
    "llm_providers": "healthy"
  },
  "version": "1.0.0"
}
```

## Multi-Agent Endpoints

### POST /api/v1/agents/research

Execute a research task using the Research Agent.

**Request Body:**
```json
{
  "task": "Research the latest trends in AI",
  "context": "Focus on enterprise applications",
  "parameters": {
    "depth": "comprehensive",
    "sources": ["academic", "industry"]
  }
}
```

**Response:**
```json
{
  "task_id": "research_1640995200.123",
  "status": "completed",
  "result": {
    "summary": "Key findings...",
    "sources": ["source1.com", "source2.com"],
    "insights": ["insight1", "insight2"]
  },
  "timestamp": "2024-01-01T00:00:00Z",
  "agent_type": "research"
}
```

### POST /api/v1/agents/analyze

Execute a data analysis task.

**Request Body:**
```json
{
  "task": "Analyze sales data trends",
  "context": "Q4 2023 performance",
  "parameters": {
    "data_source": "sales_db",
    "analysis_type": "trend_analysis"
  }
}
```

### POST /api/v1/agents/generate

Generate content using the Content Generation Agent.

**Request Body:**
```json
{
  "task": "Create a technical documentation",
  "context": "API endpoints documentation",
  "parameters": {
    "format": "markdown",
    "tone": "technical"
  }
}
```

### POST /api/v1/agents/workflow

Execute a multi-agent workflow.

**Request Body:**
```json
{
  "workflow_type": "research_and_analyze",
  "task_description": "Research AI trends and analyze impact",
  "agents": ["research", "data_analysis"],
  "parameters": {
    "coordination_mode": "sequential"
  }
}
```

## RAG System Endpoints

### POST /api/v1/rag/query

Query the RAG system for information.

**Request Body:**
```json
{
  "query": "What are the benefits of multi-agent systems?",
  "context": "Enterprise AI applications",
  "top_k": 5,
  "filters": {
    "category": "ai-research",
    "date_range": "2023-2024"
  }
}
```

**Response:**
```json
{
  "answer": "Multi-agent systems provide...",
  "sources": [
    {
      "document": "ai-research-paper.pdf",
      "page": 12,
      "relevance_score": 0.95,
      "excerpt": "Relevant text excerpt..."
    }
  ],
  "query_id": "rag_query_123",
  "processing_time": 0.45
}
```

### POST /api/v1/rag/ingest

Ingest documents into the RAG system.

**Request Body:**
```json
{
  "documents": [
    {
      "content": "Document content...",
      "metadata": {
        "title": "AI Research Paper",
        "author": "Dr. Smith",
        "category": "research"
      }
    }
  ],
  "collection": "ai_papers"
}
```

### GET /api/v1/rag/documents

List documents in the RAG system.

**Query Parameters:**
- `collection`: Filter by collection name
- `limit`: Number of documents to return (default: 10)
- `offset`: Pagination offset (default: 0)

## Knowledge Graph Endpoints

### POST /api/v1/kg/query

Execute a query against the knowledge graph.

**Request Body:**
```json
{
  "query": "MATCH (n:Person)-[:WORKS_AT]->(c:Company) RETURN n.name, c.name",
  "parameters": {
    "limit": 100
  }
}
```

### POST /api/v1/kg/entities

Create or update entities in the knowledge graph.

**Request Body:**
```json
{
  "entities": [
    {
      "type": "Person",
      "properties": {
        "name": "John Doe",
        "role": "Data Scientist"
      }
    }
  ]
}
```

### GET /api/v1/kg/relationships

Get relationships between entities.

**Query Parameters:**
- `entity_id`: ID of the entity
- `relationship_type`: Type of relationship
- `depth`: Relationship depth (default: 1)

## Error Responses

### 400 Bad Request
```json
{
  "status": "error",
  "message": "Invalid request parameters",
  "details": {
    "field": "task",
    "error": "Field is required"
  }
}
```

### 500 Internal Server Error
```json
{
  "status": "error", 
  "message": "Internal server error",
  "error_id": "err_123456"
}
```

## Rate Limiting

The API implements rate limiting to prevent abuse:
- 100 requests per minute per IP
- 1000 requests per hour per IP

Rate limit headers are included in responses:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## SDK Examples

### Python SDK
```python
import httpx

client = httpx.Client(base_url="http://localhost:8000")

# Research task
response = client.post("/api/v1/agents/research", json={
    "task": "Research quantum computing applications",
    "parameters": {"depth": "detailed"}
})

print(response.json())
```

### JavaScript SDK
```javascript
const response = await fetch('http://localhost:8000/api/v1/rag/query', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    query: 'What is machine learning?',
    top_k: 3
  })
});

const data = await response.json();
console.log(data);
```

## Websocket Endpoints

For real-time updates on long-running tasks:

### WS /ws/tasks/{task_id}

Connect to receive real-time updates about task progress.

**Message Format:**
```json
{
  "type": "progress|completed|error",
  "task_id": "task_123",
  "data": {
    "progress": 75,
    "stage": "processing"
  }
}
```