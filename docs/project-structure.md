# Project Structure Quick Reference

This document provides a quick overview of the Enterprise AI Assistant Platform's project structure and key files.

## Root Directory

```
enterprise-ai-assistant-platform/
├── main.py                     # Application entry point
├── requirements.txt            # Python dependencies
├── requirements-test.txt       # Test dependencies
├── pyproject.toml             # Project configuration
├── docker-compose.yml         # Docker services
├── Dockerfile                 # Application container
├── .env.example              # Environment configuration template
├── README.md                 # Project documentation
├── CHANGELOG.md              # Version history
├── CONTRIBUTING.md           # Contribution guidelines
├── LICENSE                   # MIT license
└── run_tests.py             # Test runner script
```

## Core Application Structure

```
├── agents/                    # Multi-agent AI system
│   ├── __init__.py
│   ├── research_agent.py     # Research and information gathering
│   ├── data_analysis_agent.py # Data processing and analytics
│   ├── content_generation_agent.py # Content creation
│   └── crew_manager.py       # Multi-agent orchestration
├── api/                      # FastAPI routes and endpoints
│   ├── __init__.py
│   └── routes/
│       ├── __init__.py
│       ├── agents.py         # Agent interaction endpoints
│       ├── rag.py           # RAG system endpoints
│       ├── knowledge_graph.py # Knowledge graph endpoints
│       └── health.py        # Health check endpoints
├── core/                     # Core system components
│   ├── __init__.py
│   ├── config.py            # Configuration management
│   └── logging.py           # Structured logging setup
├── knowledge_graph/          # Knowledge graph system
│   ├── __init__.py
│   ├── knowledge_graph_system.py # Graph operations
│   └── neo4j_manager.py     # Neo4j database management
├── llm_providers/           # LLM provider abstractions
│   ├── __init__.py
│   └── provider_manager.py  # Multi-provider management
├── mlops/                   # MLOps and monitoring
│   ├── __init__.py
│   └── monitoring.py        # Metrics and health checks
└── rag/                     # RAG system implementation
    ├── __init__.py
    ├── rag_system.py        # Core RAG functionality
    ├── vector_store.py      # Vector database management
    └── document_processor.py # Document ingestion
```

## Testing Structure

```
tests/
├── conftest.py              # Shared test configuration
├── README.md               # Testing documentation
├── unit/                   # Unit tests
│   ├── test_config.py
│   ├── test_logging.py
│   ├── test_research_agent.py
│   ├── test_data_analysis_agent.py
│   ├── test_health_routes.py
│   ├── test_rag_system.py
│   └── test_vector_store.py
├── integration/            # Integration tests
│   └── test_main_integration.py
└── e2e/                   # End-to-end tests
    └── test_platform_e2e.py
```

## Documentation Structure

```
docs/
├── README.md               # Documentation index
├── api-reference.md        # Complete API documentation
├── deployment.md          # Deployment guides
├── faq.md                 # Frequently asked questions
└── adr/                   # Architecture Decision Records
    └── adr-001-multi-agent-architecture.md
```

## Configuration Files

```
├── .github/
│   └── copilot-instructions.md # GitHub Copilot instructions
├── .vscode/                # VS Code workspace settings
├── pyproject.toml         # Python project configuration
├── docker-compose.yml     # Docker services configuration
├── Dockerfile            # Application container definition
└── .env.example          # Environment variables template
```

## Key Files by Function

### Application Entry Points
- `main.py` - FastAPI application and startup logic
- `run_tests.py` - Test execution script

### Configuration
- `core/config.py` - Application settings and environment variables
- `.env.example` - Environment configuration template
- `pyproject.toml` - Project metadata and tool configuration

### API Layer
- `api/routes/agents.py` - Multi-agent workflow endpoints
- `api/routes/rag.py` - RAG query and ingestion endpoints
- `api/routes/knowledge_graph.py` - Knowledge graph operations
- `api/routes/health.py` - System health monitoring

### AI Components
- `agents/research_agent.py` - Information gathering capabilities
- `agents/data_analysis_agent.py` - Data processing and analytics
- `agents/content_generation_agent.py` - Content creation
- `agents/crew_manager.py` - Multi-agent coordination

### Data Layer
- `rag/vector_store.py` - Vector database operations (ChromaDB/Pinecone)
- `knowledge_graph/neo4j_manager.py` - Graph database operations
- `rag/document_processor.py` - Document ingestion and processing

### Infrastructure
- `docker-compose.yml` - Multi-service deployment
- `mlops/monitoring.py` - System monitoring and metrics
- `core/logging.py` - Structured logging configuration

### Testing
- `tests/conftest.py` - Shared test fixtures and configuration
- `tests/unit/` - Component-level testing
- `tests/integration/` - Service interaction testing
- `tests/e2e/` - End-to-end workflow testing

## Important Commands

### Development
```bash
# Start application
python -m uvicorn main:app --reload

# Run tests
python -m pytest

# Start services
docker-compose up -d
```

### Docker
```bash
# Build and run everything
docker-compose up --build

# View logs
docker-compose logs -f enterprise-ai-api

# Stop services
docker-compose down
```

### Testing
```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=. --cov-report=html

# Run specific test types
python -m pytest tests/unit/
python -m pytest tests/integration/
python -m pytest tests/e2e/
```

## Environment Setup Checklist

1. ✅ Python 3.11+ installed
2. ✅ Virtual environment created and activated
3. ✅ Dependencies installed (`pip install -r requirements.txt`)
4. ✅ Environment file configured (`.env` from `.env.example`)
5. ✅ Docker services started (`docker-compose up -d`)
6. ✅ Application running (`python -m uvicorn main:app --reload`)
7. ✅ Tests passing (`python -m pytest`)

## Quick Navigation

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health  
- **Neo4j Browser**: http://localhost:7474
- **MLflow UI**: http://localhost:5000
- **Test Coverage**: Open `htmlcov/index.html` after running tests with coverage