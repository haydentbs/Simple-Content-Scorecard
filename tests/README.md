# Test Suite Documentation

## Overview

This test suite provides comprehensive testing for the Financial Content Analysis System, covering all major components including MCP server setup, graph building, parallel execution, and prompt functionality.

## Test Structure

```
tests/
├── __init__.py                 # Package initialization
├── test_graph_building.py      # Graph construction and validation tests
├── test_mcp_server.py          # MCP server functionality tests
├── test_parallel_execution.py  # Parallel execution and state merging tests
├── test_prompts_and_metrics.py # Prompt building and metric validation tests
└── test_integration.py         # End-to-end integration tests
```

## Test Categories

### 🏗️ **Graph Building Tests** (`test_graph_building.py`)
- **Purpose**: Test graph construction, node creation, and edge wiring
- **Coverage**: 
  - Graph compilation and validation
  - Node structure verification
  - Edge connectivity checks
  - Cycle detection
  - Custom graph specification support

**Key Tests**:
- `test_make_graph_creates_state_graph()` - Verifies graph compilation
- `test_parallel_metrics_fans_out_correctly()` - Checks parallel execution structure
- `test_no_cycles_in_graph()` - Ensures DAG structure
- `test_graph_spec_has_required_nodes()` - Validates all required nodes exist

### 🔌 **MCP Server Tests** (`test_mcp_server.py`)
- **Purpose**: Test MCP server setup, import paths, and tool functionality
- **Coverage**:
  - Server configuration and setup
  - Import path resolution
  - Tool registration and signatures
  - Error handling and edge cases
  - Integration with main graph system

**Key Tests**:
- `test_mcp_server_imports_successfully()` - Verifies server can be imported
- `test_mcp_server_path_setup()` - Checks import path resolution
- `test_generate_feedback_tool_integration()` - Tests tool functionality
- `test_mcp_server_handles_graph_errors()` - Tests error handling

### ⚡ **Parallel Execution Tests** (`test_parallel_execution.py`)
- **Purpose**: Test parallel metric evaluation and state merging
- **Coverage**:
  - Parallel node execution
  - State merging and reduction
  - Performance characteristics
  - Edge case handling
  - Flow coordination

**Key Tests**:
- `test_parallel_metrics_node_returns_empty_state()` - Verifies coordination node
- `test_score_merging_function()` - Tests state merging logic
- `test_complete_parallel_flow()` - End-to-end parallel execution
- `test_parallel_execution_timing()` - Performance validation

### 📝 **Prompts and Metrics Tests** (`test_prompts_and_metrics.py`)
- **Purpose**: Test prompt building and metric specification
- **Coverage**:
  - Prompt structure and content
  - Financial industry context
  - Metric specification validation
  - Prompt integration and consistency
  - Output format requirements

**Key Tests**:
- `test_build_metric_system_prompt_structure()` - Verifies prompt structure
- `test_prompts_prioritize_compliance()` - Checks compliance focus
- `test_metrics_have_financial_context()` - Validates industry context
- `test_prompts_share_common_language()` - Ensures consistency

### 🔗 **Integration Tests** (`test_integration.py`)
- **Purpose**: Test complete system functionality end-to-end
- **Coverage**:
  - Full system execution
  - MCP integration
  - System robustness
  - Performance characteristics
  - Configuration validation

**Key Tests**:
- `test_end_to_end_execution()` - Complete system validation
- `test_mcp_server_tool_integration()` - MCP integration testing
- `test_system_robustness()` - Error handling and edge cases
- `test_performance_characteristics()` - Performance validation

## Running Tests

### Prerequisites

Install test dependencies:
```bash
pip install -r requirements-test.txt
```

### Basic Test Execution

**Run all tests:**
```bash
python -m pytest tests/
```

**Run with verbose output:**
```bash
python -m pytest tests/ -v
```

**Run specific test file:**
```bash
python -m pytest tests/test_graph_building.py -v
```

**Run specific test class:**
```bash
python -m pytest tests/test_graph_building.py::TestGraphBuilding -v
```

**Run specific test method:**
```bash
python -m pytest tests/test_graph_building.py::TestGraphBuilding::test_make_graph_creates_state_graph -v
```

### Using the Test Runner Script

**Run all tests:**
```bash
python run_tests.py
```

**Run specific category:**
```bash
python run_tests.py --category unit
python run_tests.py --category integration
python run_tests.py --category mcp
```

**Run with coverage:**
```bash
python run_tests.py --coverage
```

**Skip slow tests:**
```bash
python run_tests.py --fast
```

**Verbose output:**
```bash
python run_tests.py --verbose
```

### Test Categories and Markers

Use pytest markers to run specific test categories:

```bash
# Unit tests only
pytest -m unit

# Integration tests only
pytest -m integration

# MCP-related tests
pytest -m mcp

# Graph-related tests
pytest -m graph

# Parallel execution tests
pytest -m parallel

# Prompt and metric tests
pytest -m prompts

# Skip slow tests
pytest -m "not slow"
```

## Test Configuration

### Pytest Configuration (`pytest.ini`)

- **Test discovery**: Automatically finds tests in `tests/` directory
- **Markers**: Defines test categories and markers
- **Output**: Verbose output with short tracebacks
- **Warnings**: Disables common warnings for cleaner output

### Coverage Configuration

When running with `--coverage`:
- Generates HTML coverage report in `htmlcov/` directory
- Shows terminal coverage summary
- Covers `src/` and `mcp/` directories

## Test Data and Mocking

### Mocking Strategy

The test suite uses extensive mocking to:
- **Isolate components**: Test individual units without external dependencies
- **Control behavior**: Simulate various scenarios and edge cases
- **Speed execution**: Avoid slow external API calls
- **Ensure reliability**: Tests don't depend on external services

### Key Mocked Components

- **Agent Factory**: Mocks LLM agent creation and responses
- **Graph Execution**: Mocks LangGraph execution for unit testing
- **External APIs**: Mocks any external service calls
- **File System**: Mocks file operations where appropriate

### Test Data Examples

```python
# Sample test content
test_content = "Test financial content for evaluation"

# Sample mock responses
mock_response = {
    "scores": {"clarity": {"score": 8, "rationale": "Good clarity"}},
    "average": 8.0,
    "top3actions": "Improve structure",
    "summary": "Good content with room for improvement"
}
```

## Writing New Tests

### Test Naming Conventions

- **Files**: `test_<module_name>.py`
- **Classes**: `Test<ClassName>`
- **Methods**: `test_<description>`

### Test Structure

```python
class TestNewFeature:
    """Test description for the new feature."""
    
    def test_specific_functionality(self):
        """Test specific functionality description."""
        # Arrange
        input_data = "test input"
        
        # Act
        result = function_under_test(input_data)
        
        # Assert
        assert result == expected_output
```

### Adding New Test Categories

1. **Create test file**: `tests/test_new_category.py`
2. **Add marker**: Update `pytest.ini` with new marker
3. **Update test runner**: Add category to `run_tests.py` choices
4. **Document**: Add category description to this README

## Continuous Integration

### GitHub Actions

The test suite is designed to work with CI/CD pipelines:
- **Fast execution**: Most tests complete in under 30 seconds
- **Isolated tests**: Tests don't depend on external state
- **Clear failures**: Tests provide clear error messages
- **Coverage reporting**: Generates coverage reports for CI

### Pre-commit Hooks

Recommended pre-commit hooks:
```bash
# Install pre-commit
pip install pre-commit

# Install hooks
pre-commit install

# Run manually
pre-commit run --all-files
```

## Troubleshooting

### Common Issues

**Import Errors**:
- Ensure you're running from project root
- Check that `tests/` directory exists
- Verify all dependencies are installed

**Test Failures**:
- Check test output for specific error messages
- Verify mock setup is correct
- Ensure test data matches expected format

**Performance Issues**:
- Use `--fast` flag to skip slow tests
- Check for unnecessary external calls
- Verify mocking is working correctly

### Debug Mode

Run tests with debug output:
```bash
pytest tests/ -v -s --tb=long
```

### Test Isolation

Ensure tests don't interfere with each other:
```bash
pytest tests/ --dist=no
```

## Performance Benchmarks

### Expected Test Times

- **Unit tests**: < 5 seconds total
- **Integration tests**: < 10 seconds total
- **Full test suite**: < 30 seconds total
- **With coverage**: < 60 seconds total

### Performance Monitoring

Use pytest-benchmark for performance testing:
```bash
pytest tests/ --benchmark-only
```

## Contributing

### Adding Tests

1. **Follow naming conventions**
2. **Use appropriate markers**
3. **Mock external dependencies**
4. **Provide clear assertions**
5. **Document test purpose**

### Test Quality Standards

- **Coverage**: Aim for >90% code coverage
- **Isolation**: Tests should not depend on each other
- **Clarity**: Test names and assertions should be clear
- **Maintainability**: Tests should be easy to understand and modify

### Review Process

1. **Run full test suite**: `python run_tests.py --coverage`
2. **Check coverage**: Ensure new code is tested
3. **Verify isolation**: Tests don't interfere with each other
4. **Document changes**: Update this README if needed
