# Testing Documentation

This document provides comprehensive information about the test suite for the Enterprise AI Assistant Platform.

## Test Structure

The test suite is organized into three main categories:

```text
tests/
├── conftest.py          # Shared test configuration and fixtures
├── unit/                # Unit tests for individual components
│   ├── test_config.py
│   ├── test_logging.py
│   ├── test_research_agent.py
│   ├── test_data_analysis_agent.py
│   ├── test_health_routes.py
│   ├── test_rag_system.py
│   └── test_vector_store.py
├── integration/         # Integration tests for component interactions
│   └── test_main_integration.py
└── e2e/                # End-to-end tests for complete workflows
    └── test_platform_e2e.py
```

## Test Categories

### Unit Tests

- Test individual components in isolation
- Mock external dependencies
- Fast execution
- High coverage of edge cases

### Integration Tests

- Test component interactions
- Use real implementations where possible
- Test service initialization and configuration
- Validate API endpoint integration

### End-to-End Tests

- Test complete user workflows
- Validate system behavior from external perspective
- Performance and reliability testing
- API documentation validation

## Running Tests

### Prerequisites

Install test dependencies:
```bash
pip install -r requirements-test.txt
```

### Quick Start

Run all tests:
```bash
# Using pytest directly
python -m pytest tests/ -v

# Using the test runner script
python run_tests.py --all

# Using the batch script (Windows)
test.bat all
```

### Running Specific Test Categories

```bash
# Unit tests only
python -m pytest tests/unit/ -v
python run_tests.py --unit

# Integration tests only
python -m pytest tests/integration/ -v
python run_tests.py --integration

# End-to-end tests only
python -m pytest tests/e2e/ -v
python run_tests.py --e2e
```

### Running Specific Tests

```bash
# Run a specific test file
python -m pytest tests/unit/test_config.py -v

# Run a specific test function
python -m pytest tests/unit/test_config.py::TestSettings::test_default_settings -v

# Run tests matching a pattern
python -m pytest -k "test_health" -v
```

### Coverage Reports

Generate coverage reports:
```bash
# Terminal coverage report
python -m pytest tests/ --cov=. --cov-report=term-missing

# HTML coverage report
python -m pytest tests/ --cov=. --cov-report=html
# Open htmlcov/index.html in browser

# XML coverage report (for CI/CD)
python -m pytest tests/ --cov=. --cov-report=xml
```

## Test Configuration

### pytest Configuration

The test configuration is defined in `pyproject.toml`:

```toml
[tool.pytest.ini_options]
minversion = "6.0"
addopts = [
    "--strict-markers",
    "--strict-config", 
    "--verbose",
    "-ra",
    "--cov=.",
    "--cov-report=term-missing",
]
testpaths = ["tests"]
asyncio_mode = "auto"
```

### Test Fixtures

Common fixtures are defined in `tests/conftest.py`:

- `test_settings`: Test configuration settings
- `client`: FastAPI test client
- `mock_llm_provider`: Mock LLM provider for testing
- `mock_vector_store`: Mock vector store for testing
- `mock_neo4j_manager`: Mock Neo4j manager for testing
- `sample_document`: Sample document data
- `sample_agent_task`: Sample agent task data
- `sample_rag_query`: Sample RAG query data

## Writing Tests

### Test Naming Conventions

- Test files: `test_*.py`
- Test classes: `Test*`
- Test functions: `test_*`

### Example Unit Test

```python
import pytest
from unittest.mock import AsyncMock, patch
from my_module import MyClass

class TestMyClass:
    @pytest.fixture
    def my_instance(self):
        return MyClass()
    
    def test_initialization(self, my_instance):
        assert my_instance is not None
    
    @pytest.mark.asyncio
    async def test_async_method(self, my_instance):
        with patch.object(my_instance, 'dependency') as mock_dep:
            mock_dep.return_value = "test_result"
            
            result = await my_instance.async_method()
            
            assert result == "expected_result"
            mock_dep.assert_called_once()
```

### Testing Async Code

Use `@pytest.mark.asyncio` for async test functions:

```python
@pytest.mark.asyncio
async def test_async_function():
    result = await my_async_function()
    assert result is not None
```

### Mocking Dependencies

Mock external dependencies to isolate unit tests:

```python
@patch('module.external_dependency')
def test_with_mock(mock_dependency):
    mock_dependency.return_value = "mocked_value"
    result = function_using_dependency()
    assert result == "expected_result"
```

### Testing Exceptions

Test exception handling:

```python
def test_exception_handling():
    with pytest.raises(ValueError, match="Expected error message"):
        function_that_raises_error()
```

## Continuous Integration

### GitHub Actions

Example workflow for running tests in CI:

```yaml
name: Tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v3
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    - name: Install dependencies
      run: |
        pip install -r requirements-test.txt
    - name: Run tests
      run: |
        python -m pytest tests/ --cov=. --cov-report=xml
    - name: Upload coverage
      uses: codecov/codecov-action@v3
```

## Test Data and Fixtures

### Sample Data

Use the provided fixtures for consistent test data:

```python
def test_with_sample_data(sample_document, sample_agent_task):
    # Use sample_document and sample_agent_task in tests
    assert sample_document["content"] is not None
    assert sample_agent_task["task"] is not None
```

### Environment Variables

Set test-specific environment variables:

```python
@patch.dict(os.environ, {'TEST_MODE': 'true'})
def test_with_env_vars():
    # Test behavior with specific environment
    pass
```

## Performance Testing

Basic performance assertions:

```python
import time

def test_response_time():
    start_time = time.time()
    result = function_to_test()
    end_time = time.time()
    
    assert end_time - start_time < 1.0  # Should complete within 1 second
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure the project root is in Python path
2. **Async Test Failures**: Use `@pytest.mark.asyncio` and `asyncio_mode = "auto"`
3. **Mock Not Working**: Check import paths and mock targets
4. **Coverage Issues**: Exclude test files and external libraries

### Debug Mode

Run tests in debug mode with extra output:

```bash
python -m pytest tests/ -v -s --tb=long
```

### Test Discovery Issues

If tests aren't being discovered:

```bash
# List discovered tests
python -m pytest --collect-only

# Run with explicit test discovery
python -m pytest tests/ --tb=short -v
```

## Best Practices

1. **Test Independence**: Each test should be independent and not rely on others
2. **Mock External Dependencies**: Mock databases, APIs, and external services
3. **Test Edge Cases**: Include tests for error conditions and edge cases
4. **Clear Test Names**: Use descriptive test function names
5. **Arrange-Act-Assert**: Structure tests with clear setup, execution, and verification
6. **Use Fixtures**: Leverage pytest fixtures for common test setup
7. **Fast Tests**: Keep unit tests fast by mocking dependencies
8. **Regular Testing**: Run tests frequently during development

## Metrics and Goals

- **Unit Test Coverage**: Target 90%+ coverage for core modules
- **Integration Tests**: Test all major component interactions
- **E2E Tests**: Cover primary user workflows
- **Performance**: Unit tests should run in < 30 seconds
- **Reliability**: Tests should pass consistently

## Contributing

When adding new features:

1. Write tests first (TDD approach)
2. Ensure all existing tests pass
3. Add tests for new functionality
4. Update this documentation if needed
5. Run the full test suite before committing