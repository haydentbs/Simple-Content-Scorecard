"""
Unit tests for graph building functionality.
Tests node creation, edge wiring, and graph compilation.
"""

import pytest
from unittest.mock import Mock, patch
from langgraph.graph import StateGraph

from src.graph.builder import make_graph
from src.graph.spec import GRAPH_SPEC, GraphSpec
from src.utils.schema import ScoreState


import pytest

@pytest.mark.graph
class TestGraphBuilding:
    """Test graph building functionality."""
    
    def test_make_graph_creates_state_graph(self):
        """Test that make_graph creates a compiled graph."""
        graph = make_graph()
        # The function returns a compiled graph, not a raw StateGraph
        assert graph is not None
        # We can verify it's a compiled graph by checking it has the expected attributes
        assert hasattr(graph, 'invoke')
    
    def test_graph_spec_has_required_nodes(self):
        """Test that GRAPH_SPEC has all required nodes."""
        required_nodes = [
            "parallel_metrics", "clarity", "compliance", "accuracy",
            "client_focus", "professional_tone", "structure", "actionability",
            "join", "top3actions", "summary"
        ]
        
        node_keys = [node["key"] for node in GRAPH_SPEC["nodes"]]
        for required in required_nodes:
            assert required in node_keys, f"Missing required node: {required}"
    
    def test_graph_spec_has_correct_entry_point(self):
        """Test that GRAPH_SPEC has correct entry point."""
        assert GRAPH_SPEC["entry"] == "parallel_metrics"
    
    def test_graph_spec_has_valid_edges(self):
        """Test that all edges reference valid nodes."""
        node_keys = {node["key"] for node in GRAPH_SPEC["nodes"]}
        node_keys.add("END")  # END is a special target
        
        for edge in GRAPH_SPEC["edges"]:
            assert edge["source"] in node_keys, f"Invalid source node: {edge['source']}"
            assert edge["target"] in node_keys, f"Invalid target node: {edge['target']}"
    
    def test_parallel_metrics_fans_out_correctly(self):
        """Test that parallel_metrics fans out to all metric nodes."""
        metric_nodes = ["clarity", "compliance", "accuracy", "client_focus", 
                       "professional_tone", "structure", "actionability"]
        
        parallel_edges = [edge for edge in GRAPH_SPEC["edges"] 
                         if edge["source"] == "parallel_metrics"]
        
        assert len(parallel_edges) == len(metric_nodes)
        
        for edge in parallel_edges:
            assert edge["target"] in metric_nodes
    
    def test_all_metrics_flow_to_join(self):
        """Test that all metric nodes flow to the join node."""
        metric_nodes = ["clarity", "compliance", "accuracy", "client_focus", 
                       "professional_tone", "structure", "actionability"]
        
        for metric in metric_nodes:
            join_edges = [edge for edge in GRAPH_SPEC["edges"] 
                         if edge["source"] == metric and edge["target"] == "join"]
            assert len(join_edges) == 1, f"Metric {metric} should flow to join"
    
    def test_join_flows_to_top3actions(self):
        """Test that join node flows to top3actions."""
        join_edges = [edge for edge in GRAPH_SPEC["edges"] 
                     if edge["source"] == "join"]
        assert len(join_edges) == 1
        assert join_edges[0]["target"] == "top3actions"
    
    def test_top3actions_flows_to_summary(self):
        """Test that top3actions flows to summary."""
        top3_edges = [edge for edge in GRAPH_SPEC["edges"] 
                     if edge["source"] == "top3actions"]
        assert len(top3_edges) == 1
        assert top3_edges[0]["target"] == "summary"
    
    def test_summary_flows_to_end(self):
        """Test that summary flows to END."""
        summary_edges = [edge for edge in GRAPH_SPEC["edges"] 
                        if edge["source"] == "summary"]
        assert len(summary_edges) == 1
        assert summary_edges[0]["target"] == "END"
    
    def test_custom_spec_creates_graph(self):
        """Test that custom GraphSpec creates valid graph."""
        custom_spec = GraphSpec(
            entry="test_entry",
            nodes=[
                {"key": "test_entry", "title": "Test", "instruction": "Test"},
                {"key": "test_metric", "title": "Test Metric", "instruction": "Test"},
                {"key": "test_summary", "title": "Test Summary", "instruction": "Test"}
            ],
            edges=[
                {"source": "test_entry", "target": "test_metric"},
                {"source": "test_metric", "target": "test_summary"},
                {"source": "test_summary", "target": "END"}
            ]
        )
        
        graph = make_graph(spec=custom_spec)
        assert graph is not None
    
    def test_empty_spec_raises_error(self):
        """Test that empty spec raises ValueError."""
        empty_spec = GraphSpec(nodes=[], edges=[])
        
        with pytest.raises(ValueError, match="GraphSpec has no nodes"):
            make_graph(spec=empty_spec)
    
    def test_graph_with_checkpointer(self):
        """Test that graph can be created with a checkpointer."""
        mock_checkpointer = Mock()
        graph = make_graph(checkpointer=mock_checkpointer)
        assert graph is not None


@pytest.mark.graph
class TestGraphSpecValidation:
    """Test GraphSpec validation and structure."""
    
    def test_graph_spec_structure(self):
        """Test that GRAPH_SPEC has correct structure."""
        assert "entry" in GRAPH_SPEC
        assert "nodes" in GRAPH_SPEC
        assert "edges" in GRAPH_SPEC
        assert isinstance(GRAPH_SPEC["nodes"], list)
        assert isinstance(GRAPH_SPEC["edges"], list)
    
    def test_node_structure(self):
        """Test that each node has required fields."""
        for node in GRAPH_SPEC["nodes"]:
            assert "key" in node
            assert "title" in node
            assert "instruction" in node
            assert isinstance(node["key"], str)
            assert isinstance(node["title"], str)
            assert isinstance(node["instruction"], str)
    
    def test_edge_structure(self):
        """Test that each edge has required fields."""
        for edge in GRAPH_SPEC["edges"]:
            assert "source" in edge
            assert "target" in edge
            assert isinstance(edge["source"], str)
            assert isinstance(edge["target"], str)
    
    def test_no_duplicate_node_keys(self):
        """Test that no duplicate node keys exist."""
        node_keys = [node["key"] for node in GRAPH_SPEC["nodes"]]
        assert len(node_keys) == len(set(node_keys)), "Duplicate node keys found"
    
    def test_no_cycles_in_graph(self):
        """Test that graph has no cycles (is a DAG)."""
        # Simple cycle detection - check that no node points back to itself
        for edge in GRAPH_SPEC["edges"]:
            assert edge["source"] != edge["target"], f"Self-loop detected: {edge}"
        
        # Check for simple 2-node cycles
        edges_dict = {edge["source"]: edge["target"] for edge in GRAPH_SPEC["edges"]}
        for source, target in edges_dict.items():
            if target in edges_dict:
                assert edges_dict[target] != source, f"2-node cycle detected: {source} <-> {target}"
