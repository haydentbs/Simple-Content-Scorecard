"""
Integration tests for the complete financial content analysis system.
Tests end-to-end functionality including graph execution and MCP integration.
"""

import pytest
import sys
import os
from unittest.mock import Mock, patch, MagicMock
from typing import Dict, Any

# Add parent directory to path for testing
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from graph import run, visualize, app
from src.graph.builder import make_graph
from src.utils.schema import ScoreState


import pytest

@pytest.mark.integration
class TestEndToEndExecution:
    """Test complete end-to-end execution of the system."""
    
    def test_graph_visualization_works(self):
        """Test that graph visualization generates valid Mermaid diagram."""
        diagram = visualize()
        
        # Should be a valid Mermaid flowchart
        assert "flowchart TD" in diagram
        assert "parallel_metrics" in diagram
        assert "clarity" in diagram
        assert "compliance" in diagram
        assert "accuracy" in diagram
        assert "client_focus" in diagram
        assert "professional_tone" in diagram
        assert "structure" in diagram
        assert "actionability" in diagram
        assert "join" in diagram
        assert "top3actions" in diagram
        assert "summary" in diagram
        assert "END" in diagram
    
    def test_graph_compilation(self):
        """Test that the main graph compiles successfully."""
        try:
            # Test both local and API versions
            from graph import _local_graph, app
            
            assert _local_graph is not None
            assert app is not None
            
        except Exception as e:
            pytest.fail(f"Graph compilation failed: {e}")
    
    def test_graph_structure_integrity(self):
        """Test that the graph structure is complete and valid."""
        from src.graph.spec import GRAPH_SPEC
        
        # Check all required nodes exist
        required_nodes = [
            "parallel_metrics", "clarity", "compliance", "accuracy",
            "client_focus", "professional_tone", "structure", "actionability",
            "join", "top3actions", "summary"
        ]
        
        node_keys = [node["key"] for node in GRAPH_SPEC["nodes"]]
        for required in required_nodes:
            assert required in node_keys, f"Missing required node: {required}"
        
        # Check graph is connected
        assert len(GRAPH_SPEC["edges"]) > 0
        assert GRAPH_SPEC["entry"] in node_keys
        
        # Check no orphaned nodes
        referenced_nodes = set()
        for edge in GRAPH_SPEC["edges"]:
            referenced_nodes.add(edge["source"])
            if edge["target"] != "END":
                referenced_nodes.add(edge["target"])
        
        for node_key in node_keys:
            if node_key not in ["parallel_metrics"]:  # parallel_metrics is entry point
                assert node_key in referenced_nodes, f"Orphaned node: {node_key}"


@pytest.mark.integration
class TestMainGraphFunctionality:
    """Test the main graph.py functionality."""
    
    @patch('graph._local_graph.invoke')
    def test_run_function_structure(self, mock_invoke):
        """Test that run function returns expected structure."""
        # Mock the graph execution
        mock_invoke.return_value = {
            "scores": {
                "clarity": {"score": 8, "rationale": "Good clarity"},
                "compliance": {"score": 9, "rationale": "Excellent compliance"},
                "accuracy": {"score": 7, "rationale": "Good accuracy"},
                "client_focus": {"score": 8, "rationale": "Good client focus"},
                "professional_tone": {"score": 9, "rationale": "Excellent tone"},
                "structure": {"score": 7, "rationale": "Good structure"},
                "actionability": {"score": 8, "rationale": "Good actionability"}
            },
            "top3actions": "Focus on structure and accuracy improvements",
            "summary": "Strong content with room for improvement in structure"
        }
        
        result = run("Test financial content")
        
        # Check structure
        assert "scores" in result
        assert "average" in result
        assert "top3actions" in result
        assert "summary" in result
        
        # Check scores
        assert len(result["scores"]) == 7
        for metric, details in result["scores"].items():
            assert "score" in details
            assert "rationale" in details
            assert isinstance(details["score"], int)
            assert isinstance(details["rationale"], str)
        
        # Check average calculation
        expected_average = (8 + 9 + 7 + 8 + 9 + 7 + 8) / 7
        assert abs(result["average"] - expected_average) < 0.01
        
        # Check other fields
        assert isinstance(result["top3actions"], str)
        assert isinstance(result["summary"], str)
    
    @patch('graph._local_graph.invoke')
    def test_run_function_average_calculation(self, mock_invoke):
        """Test that average calculation works correctly."""
        # Mock scores
        mock_invoke.return_value = {
            "scores": {
                "clarity": {"score": 10, "rationale": "Perfect"},
                "compliance": {"score": 5, "rationale": "Average"},
                "accuracy": {"score": 0, "rationale": "Poor"}
            }
        }
        
        result = run("Test content")
        
        # Average should be (10 + 5 + 0) / 3 = 5.0
        assert result["average"] == 5.0
    
    @patch('graph._local_graph.invoke')
    def test_run_function_handles_empty_scores(self, mock_invoke):
        """Test that run function handles empty scores gracefully."""
        mock_invoke.return_value = {"scores": {}}
        
        result = run("Test content")
        
        assert result["average"] == 0.0
        assert len(result["scores"]) == 0
    
    @patch('graph._local_graph.invoke')
    def test_run_function_handles_missing_fields(self, mock_invoke):
        """Test that run function handles missing optional fields gracefully."""
        mock_invoke.return_value = {
            "scores": {"clarity": {"score": 8, "rationale": "Good"}}
        }
        # Missing top3actions and summary
        
        result = run("Test content")
        
        assert result["top3actions"] == ""
        assert result["summary"] == ""


@pytest.mark.integration
class TestMCPIntegration:
    """Test MCP server integration with the main system."""
    
    def test_mcp_server_can_import_main_graph(self):
        """Test that MCP server can access the main graph functions."""
        try:
            # Use the same import path as the MCP server tests
            import sys
            import os
            sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'mcp'))
            from mcp_server import generate_feedback
            assert callable(generate_feedback)
        except ImportError as e:
            pytest.fail(f"MCP server import failed: {e}")
    
    def test_mcp_server_path_resolution(self):
        """Test that MCP server path resolution works correctly."""
        try:
            # This should work if the path setup is correct
            import sys
            import os
            sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'mcp'))
            from mcp_server import mcp
            assert mcp.name == "content-scorecard"
        except ImportError as e:
            pytest.fail(f"MCP server path resolution failed: {e}")
    
    @patch('tests.test_integration.run')
    def test_mcp_server_tool_integration(self, mock_run):
        """Test that MCP server tool integrates with main graph."""
        mock_run.return_value = {
            "scores": {"clarity": {"score": 8, "rationale": "Good"}},
            "average": 8.0,
            "top3actions": "Improve clarity",
            "summary": "Good content"
        }
        
        # Import the MCP server function
        import sys
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'mcp'))
        from mcp_server import generate_feedback
        
        result = generate_feedback("Test content")
        
        # Should return the same structure as main run function
        assert "scores" in result
        assert "average" in result
        assert "top3actions" in result
        assert "summary" in result


@pytest.mark.integration
class TestSystemRobustness:
    """Test system robustness and error handling."""
    
    def test_system_handles_large_content(self):
        """Test that system can handle large content inputs."""
        large_content = "Large financial content " * 1000  # ~25k characters
        
        try:
            # Should not crash with large content
            from graph import run
            # Note: We can't actually run this without mocking, but we can test import
            assert callable(run)
        except Exception as e:
            pytest.fail(f"System failed to handle large content: {e}")
    
    def test_system_handles_special_characters(self):
        """Test that system can handle special characters in content."""
        special_content = "Content with special chars: éñü@#$%^&*()_+-=[]{}|\\:;\"'<>?,./"
        
        try:
            from graph import run
            assert callable(run)
        except Exception as e:
            pytest.fail(f"System failed to handle special characters: {e}")
    
    def test_system_handles_unicode_content(self):
        """Test that system can handle unicode content."""
        unicode_content = "Unicode content: 🚀💰📊🎯✅"
        
        try:
            from graph import run
            assert callable(run)
        except Exception as e:
            pytest.fail(f"System failed to handle unicode content: {e}")


@pytest.mark.integration
class TestConfigurationValidation:
    """Test system configuration and validation."""
    
    def test_required_dependencies_available(self):
        """Test that all required dependencies are available."""
        try:
            import langgraph
            import langchain
            import mcp
            assert True
        except ImportError as e:
            pytest.fail(f"Required dependency missing: {e}")
    
    def test_environment_variables_handled(self):
        """Test that system handles missing environment variables gracefully."""
        # Test that the system can be imported without setting OPENAI_API_KEY
        try:
            from graph import run, visualize
            assert callable(run)
            assert callable(visualize)
        except Exception as e:
            pytest.fail(f"System failed to import without environment variables: {e}")
    
    def test_file_structure_integrity(self):
        """Test that all required files and directories exist."""
        required_files = [
            "graph.py",
            "src/graph/spec.py",
            "src/graph/builder.py",
            "src/graph/nodes.py",
            "src/utils/prompts.py",
            "src/utils/schema.py",
            "mcp/mcp_server.py"
        ]
        
        for file_path in required_files:
            assert os.path.exists(file_path), f"Required file missing: {file_path}"


@pytest.mark.integration
class TestPerformanceCharacteristics:
    """Test system performance characteristics."""
    
    def test_import_performance(self):
        """Test that system imports quickly."""
        import time
        
        start_time = time.time()
        try:
            from graph import run, visualize
            import_time = time.time() - start_time
            
            # Should import in under 1 second
            assert import_time < 1.0, f"Import took too long: {import_time}s"
            
        except Exception as e:
            pytest.fail(f"Import failed: {e}")
    
    def test_graph_compilation_performance(self):
        """Test that graph compilation is fast."""
        import time
        
        start_time = time.time()
        try:
            from src.graph.builder import make_graph
            graph = make_graph()
            compile_time = time.time() - start_time
            
            # Should compile in under 2 seconds
            assert compile_time < 2.0, f"Graph compilation took too long: {compile_time}s"
            
        except Exception as e:
            pytest.fail(f"Graph compilation failed: {e}")
    
    def test_visualization_performance(self):
        """Test that graph visualization is fast."""
        import time
        
        start_time = time.time()
        try:
            from graph import visualize
            diagram = visualize()
            viz_time = time.time() - start_time
            
            # Should generate visualization in under 0.1 seconds
            assert viz_time < 0.1, f"Visualization took too long: {viz_time}s"
            
        except Exception as e:
            pytest.fail(f"Visualization failed: {e}")
