# Contributing to Enterprise AI Assistant Platform

Thank you for your interest in contributing to the Enterprise AI Assistant Platform! This document provides guidelines and information for contributors.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contributing Guidelines](#contributing-guidelines)
- [Code Style](#code-style)
- [Testing](#testing)
- [Documentation](#documentation)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting](#issue-reporting)

## Code of Conduct

This project follows a Code of Conduct to ensure a welcoming environment for all contributors. Please read and follow these guidelines:

- Be respectful and inclusive
- Use welcoming and inclusive language
- Focus on what is best for the community
- Show empathy towards other community members
- Be collaborative and constructive

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Docker and Docker Compose
- Git
- Basic knowledge of FastAPI, async Python, and AI/ML concepts

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/your-username/enterprise-ai-assistant-platform.git
   cd enterprise-ai-assistant-platform
   ```

3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/original-owner/enterprise-ai-assistant-platform.git
   ```

## Development Setup

### 1. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
pip install -r requirements-test.txt
```

### 3. Set Up Environment

```bash
cp .env.example .env
# Edit .env with your configuration
```

### 4. Start Services

```bash
docker-compose up -d neo4j postgres chromadb mlflow
```

### 5. Run Tests

```bash
python -m pytest
```

### 6. Start Application

```bash
python -m uvicorn main:app --reload
```

## Contributing Guidelines

### Types of Contributions

We welcome several types of contributions:

- **Bug fixes**: Fix issues in existing code
- **Feature additions**: Add new functionality
- **Documentation improvements**: Enhance or add documentation
- **Performance optimizations**: Improve system performance
- **Test coverage**: Add or improve tests
- **Code quality**: Refactoring and cleanup

### Before You Start

1. **Check existing issues**: Look for existing issues or discussions
2. **Create an issue**: For new features or major changes, create an issue first
3. **Discuss approach**: Engage with maintainers to discuss your approach
4. **Small commits**: Break large changes into smaller, focused commits

### Branching Strategy

- `main`: Stable, production-ready code
- `develop`: Integration branch for development
- `feature/*`: Feature development branches
- `bugfix/*`: Bug fix branches
- `hotfix/*`: Critical bug fixes for production

Create feature branches from `develop`:

```bash
git checkout develop
git pull upstream develop
git checkout -b feature/your-feature-name
```

## Code Style

### Python Code Style

We follow PEP 8 with some project-specific guidelines:

#### Formatting

- Use **4 spaces** for indentation
- Maximum line length: **88 characters** (Black formatter)
- Use **double quotes** for strings
- Use **f-strings** for string formatting

#### Code Organization

```python
# Standard library imports
import asyncio
import os
from typing import Dict, List, Optional

# Third-party imports
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Local imports
from core.config import settings
from agents.research_agent import ResearchAgent
```

#### Naming Conventions

- **Classes**: PascalCase (`ResearchAgent`)
- **Functions/Variables**: snake_case (`execute_task`)
- **Constants**: UPPER_SNAKE_CASE (`MAX_RETRIES`)
- **Private methods**: Leading underscore (`_internal_method`)

#### Type Hints

Always use type hints:

```python
from typing import Dict, List, Optional, Any

async def process_data(
    data: List[Dict[str, Any]], 
    config: Optional[Dict[str, str]] = None
) -> Dict[str, Any]:
    """Process data with optional configuration."""
    # Implementation
    pass
```

#### Docstrings

Use Google-style docstrings:

```python
def calculate_similarity(text1: str, text2: str) -> float:
    """Calculate semantic similarity between two texts.
    
    Args:
        text1: First text string
        text2: Second text string
    
    Returns:
        Similarity score between 0 and 1
        
    Raises:
        ValueError: If either text is empty
    """
    pass
```

### Code Quality Tools

We use several tools to maintain code quality:

```bash
# Format code
black .

# Sort imports
isort .

# Type checking
mypy .

# Linting
flake8 .

# Security checks
bandit -r .
```

Run all checks:

```bash
python -m pytest --cov=. --mypy --flake8 --black --isort
```

## Testing

### Test Structure

```
tests/
├── conftest.py          # Shared fixtures
├── unit/               # Unit tests
├── integration/        # Integration tests
└── e2e/               # End-to-end tests
```

### Writing Tests

#### Unit Tests

Test individual components in isolation:

```python
import pytest
from unittest.mock import AsyncMock, patch

from agents.research_agent import ResearchAgent

class TestResearchAgent:
    @pytest.fixture
    def agent(self):
        return ResearchAgent()
    
    @pytest.mark.asyncio
    async def test_execute_research_task(self, agent):
        """Test research task execution."""
        # Arrange
        task = "Research AI trends"
        
        # Act
        result = await agent.execute(task)
        
        # Assert
        assert result["status"] == "completed"
        assert "insights" in result
```

#### Integration Tests

Test component interactions:

```python
@pytest.mark.integration
async def test_rag_system_integration(client):
    """Test RAG system with real components."""
    # Test document ingestion
    response = await client.post("/api/v1/rag/ingest", json={
        "documents": [{"content": "Test document"}]
    })
    assert response.status_code == 200
    
    # Test query
    response = await client.post("/api/v1/rag/query", json={
        "query": "Test query"
    })
    assert response.status_code == 200
```

#### Test Fixtures

Create reusable test data:

```python
@pytest.fixture
def sample_document():
    return {
        "content": "Sample document content",
        "metadata": {
            "title": "Test Document",
            "category": "test"
        }
    }
```

### Test Guidelines

- **Test naming**: Use descriptive names (`test_should_return_error_when_invalid_input`)
- **Test isolation**: Each test should be independent
- **Mock externals**: Mock external APIs and services
- **Coverage**: Aim for 90%+ code coverage
- **Performance**: Keep unit tests fast (< 1 second each)

## Documentation

### Types of Documentation

1. **API Documentation**: Automatically generated from code
2. **User Guides**: How to use the platform
3. **Developer Guides**: How to contribute and extend
4. **Architecture Documentation**: System design and decisions

### Writing Documentation

- Use **Markdown** for all documentation
- Keep language **clear and concise**
- Include **code examples** where helpful
- Update documentation with code changes
- Use **diagrams** for complex concepts

### Documentation Structure

```
docs/
├── api-reference.md     # API documentation
├── deployment.md        # Deployment guides
├── faq.md              # Frequently asked questions
├── adr/                # Architecture Decision Records
└── guides/             # User and developer guides
```

## Pull Request Process

### Before Submitting

1. **Update your branch**: Rebase on latest `develop`
2. **Run tests**: Ensure all tests pass
3. **Check formatting**: Run code formatters and linters
4. **Update documentation**: Update relevant documentation
5. **Write descriptive commits**: Use clear commit messages

### Pull Request Checklist

- [ ] Tests pass locally
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] Commit messages are clear
- [ ] PR description explains changes
- [ ] Breaking changes are documented

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Code refactoring

## Testing
- [ ] Unit tests added/updated
- [ ] Integration tests added/updated
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests pass
```

### Review Process

1. **Automated checks**: CI/CD pipeline runs automatically
2. **Peer review**: At least one maintainer reviews the PR
3. **Feedback addressed**: Make requested changes
4. **Final approval**: Maintainer approves and merges

## Issue Reporting

### Bug Reports

Use the bug report template:

```markdown
**Describe the bug**
Clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen.

**Environment:**
- OS: [e.g. Windows 10]
- Python version: [e.g. 3.11.0]
- Browser [if applicable]

**Additional context**
Any other context about the problem.
```

### Feature Requests

Use the feature request template:

```markdown
**Is your feature request related to a problem?**
Clear description of the problem.

**Describe the solution you'd like**
Clear description of what you want to happen.

**Describe alternatives you've considered**
Other solutions you've considered.

**Additional context**
Any other context about the feature request.
```

### Issue Labels

- `bug`: Something isn't working
- `enhancement`: New feature or request
- `documentation`: Improvements to documentation
- `good first issue`: Good for newcomers
- `help wanted`: Extra attention is needed
- `priority-high`: High priority issue

## Development Workflow

### Daily Development

1. **Start with issues**: Work on existing issues or create new ones
2. **Feature branches**: Create branches for each feature/fix
3. **Small commits**: Make focused, atomic commits
4. **Regular testing**: Run tests frequently
5. **Documentation**: Update docs as you go

### Release Process

1. **Version bump**: Update version numbers
2. **Changelog**: Update CHANGELOG.md
3. **Testing**: Run full test suite
4. **Documentation**: Ensure docs are current
5. **Release notes**: Write clear release notes

## Getting Help

- **GitHub Issues**: For bugs and feature requests
- **Discussions**: For questions and general discussion
- **Documentation**: Check existing documentation first
- **Code Review**: Ask for feedback during development

## Recognition

Contributors will be recognized in:

- `CONTRIBUTORS.md` file
- Release notes
- GitHub contributor graphs
- Special thanks in documentation

Thank you for contributing to the Enterprise AI Assistant Platform!