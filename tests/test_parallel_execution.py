"""
Unit tests for parallel execution functionality.
Tests that metrics are evaluated concurrently and results are properly merged.
"""

import pytest
import time
from unittest.mock import Mock, patch, MagicMock
from typing import Dict, Any

from src.graph.nodes import make_metric_node, make_parallel_metrics_node, make_join_node
from src.graph.builder import make_graph
from src.utils.schema import ScoreState


import pytest

@pytest.mark.parallel
class TestParallelExecution:
    """Test parallel execution of metrics."""
    
    def test_parallel_metrics_node_returns_empty_state(self):
        """Test that parallel_metrics node returns empty state (coordination only)."""
        node = make_parallel_metrics_node()
        initial_state = ScoreState(content="Test content", scores={})
        
        result = node(initial_state)
        
        assert result == {}
    
    def test_join_node_returns_empty_state(self):
        """Test that join node returns empty state (barrier only)."""
        node = make_join_node()
        initial_state = ScoreState(
            content="Test content",
            scores={
                "clarity": {"score": 8, "rationale": "Good"},
                "compliance": {"score": 9, "rationale": "Excellent"}
            }
        )
        
        result = node(initial_state)
        
        assert result == {}
    
    def test_metric_nodes_return_individual_scores(self):
        """Test that individual metric nodes return their specific scores."""
        clarity_node = make_metric_node("clarity", "Clarity", "Test instruction")
        initial_state = ScoreState(content="Test content", scores={})
        
        result = clarity_node(initial_state)
        
        assert "scores" in result
        assert "clarity" in result["scores"]
        assert "score" in result["scores"]["clarity"]
        assert "rationale" in result["scores"]["clarity"]
    
    def test_parallel_execution_structure(self):
        """Test that graph structure supports parallel execution."""
        from src.graph.spec import GRAPH_SPEC
        
        # Check that parallel_metrics fans out to all metric nodes
        parallel_edges = [edge for edge in GRAPH_SPEC["edges"] 
                         if edge["source"] == "parallel_metrics"]
        
        metric_nodes = ["clarity", "compliance", "accuracy", "client_focus", 
                       "professional_tone", "structure", "actionability"]
        
        assert len(parallel_edges) == len(metric_nodes)
        
        # Check that all metric nodes flow to join
        for metric in metric_nodes:
            join_edges = [edge for edge in GRAPH_SPEC["edges"] 
                         if edge["source"] == metric and edge["target"] == "join"]
            assert len(join_edges) == 1, f"Metric {metric} should flow to join"
    
    def test_graph_compilation_with_parallel_nodes(self):
        """Test that graph compiles successfully with parallel execution nodes."""
        try:
            graph = make_graph()
            assert graph is not None
        except Exception as e:
            pytest.fail(f"Graph compilation failed: {e}")
    
    def test_metric_node_agent_integration(self):
        """Test that metric nodes properly integrate with agent factory."""
        # Test that the node can be created and executed
        node = make_metric_node("test_metric", "Test Metric", "Test instruction")
        initial_state = ScoreState(content="Test content", scores={})
        
        # The node should be callable
        assert callable(node)
        
        # The node should return a function that can be called
        result = node(initial_state)
        
        # Should return the expected structure
        assert "scores" in result
        assert "test_metric" in result["scores"]
        # Note: We can't easily test the actual agent call without more complex mocking
        # This test verifies the node structure and execution flow


@pytest.mark.parallel
class TestStateMerging:
    """Test that parallel results are properly merged."""
    
    def test_score_merging_function(self):
        """Test the score merging function in schema."""
        from src.utils.schema import merge_score_dicts
        
        left = {"clarity": {"score": 8, "rationale": "Good"}}
        right = {"compliance": {"score": 9, "rationale": "Excellent"}}
        
        merged = merge_score_dicts(left, right)
        
        assert "clarity" in merged
        assert "compliance" in merged
        assert merged["clarity"]["score"] == 8
        assert merged["compliance"]["score"] == 9
    
    def test_score_merging_with_overlap(self):
        """Test that right scores take precedence on conflicts."""
        from src.utils.schema import merge_score_dicts
        
        left = {"clarity": {"score": 8, "rationale": "Good"}}
        right = {"clarity": {"score": 9, "rationale": "Excellent"}}
        
        merged = merge_score_dicts(left, right)
        
        assert merged["clarity"]["score"] == 9  # Right takes precedence
        assert merged["clarity"]["rationale"] == "Excellent"
    
    def test_score_merging_with_empty_dicts(self):
        """Test merging with empty dictionaries."""
        from src.utils.schema import merge_score_dicts
        
        # Empty left
        result = merge_score_dicts({}, {"clarity": {"score": 8, "rationale": "Good"}})
        assert result == {"clarity": {"score": 8, "rationale": "Good"}}
        
        # Empty right
        result = merge_score_dicts({"clarity": {"score": 8, "rationale": "Good"}}, {})
        assert result == {"clarity": {"score": 8, "rationale": "Good"}}
        
        # Both empty
        result = merge_score_dicts({}, {})
        assert result == {}


@pytest.mark.parallel
class TestParallelFlowExecution:
    """Test the complete parallel flow execution."""
    
    @patch('src.agents.factory.make_metric_agent')
    @patch('src.agents.factory.make_summary_agent')
    @patch('src.agents.factory.make_top3actions_agent')
    def test_complete_parallel_flow(self, mock_top3_agent, mock_summary_agent, mock_metric_agent):
        """Test the complete parallel flow from start to finish."""
        # Mock metric agent
        mock_metric = Mock()
        mock_metric.return_value = {"score": 8, "rationale": "Good"}
        mock_metric_agent.return_value = mock_metric
        
        # Mock summary agent
        mock_summary = Mock()
        mock_summary.return_value = "Good content with room for improvement"
        mock_summary_agent.return_value = mock_summary
        
        # Mock top3actions agent
        mock_top3 = Mock()
        mock_top3.return_value = "Focus on clarity and structure"
        mock_top3_agent.return_value = mock_top3
        
        # Create graph
        graph = make_graph()
        
        # Initial state
        initial_state = ScoreState(content="Test financial content", scores={})
        
        # Execute graph
        try:
            final_state = graph.invoke(initial_state, config={"configurable": {"thread_id": "test"}})
            
            # Verify final state structure
            assert "scores" in final_state
            assert "summary" in final_state
            assert "top3actions" in final_state
            
            # Verify all metrics were evaluated
            expected_metrics = ["clarity", "compliance", "accuracy", "client_focus", 
                              "professional_tone", "structure", "actionability"]
            
            for metric in expected_metrics:
                assert metric in final_state["scores"]
                assert "score" in final_state["scores"][metric]
                assert "rationale" in final_state["scores"][metric]
            
            # Verify summary and actions
            assert isinstance(final_state["summary"], str)
            assert isinstance(final_state["top3actions"], str)
            
        except Exception as e:
            pytest.fail(f"Graph execution failed: {e}")


@pytest.mark.parallel
class TestParallelExecutionPerformance:
    """Test performance characteristics of parallel execution."""
    
    def test_parallel_execution_functionality(self):
        """Test that parallel execution nodes work correctly."""
        # Create metric nodes
        nodes = [
            make_metric_node("clarity", "Clarity", "Test"),
            make_metric_node("compliance", "Compliance", "Test"),
            make_metric_node("accuracy", "Accuracy", "Test")
        ]
        
        initial_state = ScoreState(content="Test content", scores={})
        
        # Test that all nodes can execute
        for node in nodes:
            result = node(initial_state)
            assert "scores" in result
            assert isinstance(result["scores"], dict)
        
        # Test that parallel_metrics and join nodes work
        parallel_node = make_parallel_metrics_node()
        join_node = make_join_node()
        
        assert parallel_node(initial_state) == {}
        assert join_node(initial_state) == {}


@pytest.mark.parallel
class TestParallelExecutionEdgeCases:
    """Test edge cases in parallel execution."""
    
    def test_metric_node_with_empty_content(self):
        """Test metric node behavior with empty content."""
        node = make_metric_node("test", "Test", "Test instruction")
        initial_state = ScoreState(content="", scores={})
        
        # Should handle empty content gracefully
        try:
            result = node(initial_state)
            assert result is not None
        except Exception as e:
            pytest.fail(f"Metric node failed with empty content: {e}")
    
    def test_metric_node_with_none_content(self):
        """Test metric node behavior with None content."""
        node = make_metric_node("test", "Test", "Test instruction")
        initial_state = ScoreState(content=None, scores={})
        
        # Should handle None content gracefully
        try:
            result = node(initial_state)
            assert result is not None
        except Exception as e:
            pytest.fail(f"Metric node failed with None content: {e}")
    
    def test_parallel_metrics_node_state_preservation(self):
        """Test that parallel_metrics node preserves existing state."""
        node = make_parallel_metrics_node()
        initial_state = ScoreState(
            content="Test content",
            scores={"existing": {"score": 7, "rationale": "Existing"}}
        )
        
        result = node(initial_state)
        
        # Should return empty dict (no changes)
        assert result == {}
        
        # Original state should be unchanged
        assert initial_state["scores"]["existing"]["score"] == 7
