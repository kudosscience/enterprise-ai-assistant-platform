# FAQ - Frequently Asked Questions

## General Questions

### What is the Enterprise AI Assistant Platform?

The Enterprise AI Assistant Platform is a comprehensive GenAI platform that demonstrates enterprise-level AI capabilities including multi-agent workflows, RAG (Retrieval Augmented Generation) systems, knowledge graphs, and MLOps integration. It's designed to showcase advanced AI architectures suitable for enterprise applications.

### What are the main features?

- **Multi-Agent AI System**: Specialized agents for research, data analysis, and content generation
- **RAG System**: Advanced retrieval and generation capabilities with vector databases
- **Knowledge Graph**: Neo4j-based graph database for complex relationship modeling
- **LLM Provider Management**: Support for multiple LLM providers (OpenAI, Anthropic, Google)
- **MLOps Integration**: Experiment tracking, monitoring, and model management

### What technologies does it use?

- **Backend**: Python, FastAPI, Pydantic
- **AI/ML**: LangChain, CrewAI, Transformers, PyTorch
- **Databases**: Neo4j (graph), ChromaDB (vector), PostgreSQL (relational)
- **Monitoring**: MLflow, Prometheus
- **Testing**: pytest, httpx
- **Deployment**: Docker, Docker Compose

## Setup and Installation

### What are the system requirements?

**Minimum Requirements:**
- Python 3.11+
- 8GB RAM
- 20GB free disk space
- Docker and Docker Compose

**Recommended:**
- Python 3.11+
- 16GB+ RAM
- 50GB+ free disk space
- Docker with 8GB+ memory allocation

### How do I get API keys for LLM providers?

1. **OpenAI**: Visit [platform.openai.com](https://platform.openai.com/api-keys)
2. **Anthropic**: Visit [console.anthropic.com](https://console.anthropic.com/)
3. **Google AI**: Visit [makersuite.google.com](https://makersuite.google.com/app/apikey)

Add these keys to your `.env` file.

### Why am I getting database connection errors?

Common causes and solutions:

1. **Services not started**: Run `docker-compose up -d` to start all services
2. **Wrong connection strings**: Check your `.env` file configuration
3. **Port conflicts**: Ensure ports 7474, 7687, 5432 are not in use
4. **Docker resources**: Allocate sufficient memory to Docker (8GB+)

### How do I reset the databases?

```bash
# Stop all services
docker-compose down

# Remove volumes (WARNING: This deletes all data)
docker-compose down -v

# Start fresh
docker-compose up -d
```

## API and Usage

### How do I make API calls?

The platform provides REST APIs. Here's a basic example:

```python
import httpx

# Research task
response = httpx.post("http://localhost:8000/api/v1/agents/research", json={
    "task": "Research machine learning trends",
    "parameters": {"depth": "comprehensive"}
})

print(response.json())
```

### What's the difference between the agents?

- **Research Agent**: Specializes in information gathering, web research, and data collection
- **Data Analysis Agent**: Focuses on data processing, statistical analysis, and insights generation  
- **Content Generation Agent**: Handles content creation, documentation, and creative tasks
- **Crew Manager**: Orchestrates multi-agent workflows and coordinates tasks

### How does the RAG system work?

The RAG system:
1. Ingests documents and creates vector embeddings
2. Stores embeddings in ChromaDB vector database
3. On query, retrieves relevant document chunks
4. Combines retrieved context with user query
5. Generates response using LLM with enhanced context

### Can I use it without API keys?

The platform will start without API keys, but LLM-dependent features will not work. You can:
- Test the API endpoints
- Explore the health checks
- Run the test suite
- Use mock providers for development

## Development and Testing

### How do I run tests?

```bash
# Run all tests
python -m pytest

# Run specific categories
python -m pytest tests/unit/
python -m pytest tests/integration/
python -m pytest tests/e2e/

# Run with coverage
python -m pytest --cov=. --cov-report=html
```

### How do I add new agents?

1. Create a new agent class in the `agents/` directory
2. Inherit from a base agent class
3. Implement the `execute` method
4. Add API endpoints in `api/routes/agents.py`
5. Write tests for the new agent
6. Update documentation

### How do I contribute?

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Ensure all tests pass
6. Submit a pull request

## Deployment and Production

### How do I deploy to production?

See the [Deployment Guide](deployment.md) for detailed instructions. Quick overview:

1. Configure production environment variables
2. Use Docker Compose for simple deployments
3. Consider Kubernetes for scalable deployments
4. Set up monitoring and logging
5. Implement proper security measures

### How do I scale the application?

Options for scaling:

- **Horizontal scaling**: Deploy multiple instances behind a load balancer
- **Database scaling**: Use Neo4j clustering, PostgreSQL read replicas
- **Caching**: Implement Redis for caching frequently accessed data
- **Async processing**: Use background task queues for long-running operations

### What about security?

Security considerations:

- Implement authentication and authorization
- Use HTTPS in production
- Secure API keys and secrets
- Implement rate limiting
- Regular security audits
- Input validation and sanitization

## Troubleshooting

### The application won't start

Check these common issues:

1. **Port conflicts**: Ensure ports 8000, 7474, 7687, 5432 are available
2. **Python version**: Ensure you're using Python 3.11+
3. **Dependencies**: Run `pip install -r requirements.txt`
4. **Environment**: Check your `.env` file is properly configured
5. **Docker**: Ensure Docker is running and has sufficient resources

### I'm getting memory errors

Solutions:

1. **Increase Docker memory**: Allocate 8GB+ to Docker
2. **Close other applications**: Free up system memory
3. **Optimize queries**: Check for inefficient database queries
4. **Restart services**: `docker-compose restart`

### Tests are failing

Common causes:

1. **Services not running**: Start with `docker-compose up -d`
2. **Database state**: Reset databases if needed
3. **Environment variables**: Ensure test environment is properly configured
4. **Dependencies**: Update test dependencies

### Performance is slow

Optimization tips:

1. **Enable caching**: Implement Redis caching
2. **Database indexes**: Ensure proper database indexing
3. **Connection pooling**: Use database connection pools
4. **Async operations**: Use async/await for I/O operations
5. **Resource allocation**: Increase memory and CPU allocation

### How do I check logs?

```bash
# Docker Compose logs
docker-compose logs -f enterprise-ai-api

# Specific service logs
docker-compose logs neo4j
docker-compose logs chromadb

# Application logs (if configured)
tail -f logs/app.log
```

## Advanced Topics

### Can I add custom LLM providers?

Yes, implement the `LLMProvider` interface:

```python
from llm_providers.base import LLMProvider

class CustomProvider(LLMProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
    
    async def generate(self, prompt: str, **kwargs) -> str:
        # Implement your provider logic
        pass
```

### How do I extend the knowledge graph?

1. Define new node types and relationships in Neo4j
2. Create corresponding Pydantic models
3. Implement CRUD operations in `knowledge_graph/`
4. Add API endpoints
5. Write tests

### Can I use different vector databases?

Yes, implement the `VectorStore` interface:

```python
from rag.base import VectorStore

class CustomVectorStore(VectorStore):
    async def add_documents(self, documents: List[Document]):
        # Implement document ingestion
        pass
    
    async def similarity_search(self, query: str, k: int = 5):
        # Implement similarity search
        pass
```

### How do I add monitoring metrics?

Use Prometheus metrics:

```python
from prometheus_client import Counter, Histogram

request_counter = Counter('requests_total', 'Total requests')
response_time = Histogram('response_time_seconds', 'Response time')

@response_time.time()
def process_request():
    request_counter.inc()
    # Process request logic
```

## Support and Community

### Where can I get help?

- Create an issue in the GitHub repository
- Check existing documentation
- Review the troubleshooting section
- Join community discussions

### How do I report bugs?

1. Check if the issue already exists
2. Provide a clear description
3. Include steps to reproduce
4. Add relevant logs and error messages
5. Specify your environment details

### How do I request features?

1. Create a GitHub issue with the "enhancement" label
2. Describe the feature and use case
3. Explain the expected behavior
4. Consider contributing the feature yourself

### Is there a roadmap?

Check the GitHub issues and project boards for planned features and improvements.