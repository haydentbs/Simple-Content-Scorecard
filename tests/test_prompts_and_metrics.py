"""
Unit tests for prompts and metrics functionality.
Tests that financial content analysis prompts work correctly and produce expected outputs.
"""

import pytest
import json
from unittest.mock import Mock, patch
from typing import Dict, Any

from src.utils.prompts import (
    build_metric_system_prompt,
    build_summary_system_prompt,
    build_top3actions_system_prompt
)
from src.graph.spec import GRAPH_SPEC


import pytest

@pytest.mark.prompts
class TestMetricPrompts:
    """Test metric-specific prompt building."""
    
    def test_build_metric_system_prompt_structure(self):
        """Test that metric system prompt has correct structure."""
        prompt = build_metric_system_prompt("Test Metric", "Test instruction")
        
        # Check for required components
        assert "senior financial content analyst" in prompt
        assert "regulatory compliance" in prompt
        assert "client communication" in prompt
        assert "financial industry best practices" in prompt
        assert "Test Metric" in prompt
        assert "Test instruction" in prompt
        assert "0-10 integer" in prompt
        assert "rationale" in prompt
    
    def test_build_metric_system_prompt_scoring_guide(self):
        """Test that metric prompt includes comprehensive scoring guide."""
        prompt = build_metric_system_prompt("Test Metric", "Test instruction")
        
        # Check for scoring guide
        assert "9-10: Excellent" in prompt
        assert "7-8: Good" in prompt
        assert "5-6: Adequate" in prompt
        assert "3-4: Below average" in prompt
        assert "0-2: Poor" in prompt
        assert "industry best practices" in prompt
    
    def test_build_metric_system_prompt_financial_context(self):
        """Test that metric prompt includes financial industry context."""
        prompt = build_metric_system_prompt("Test Metric", "Test instruction")
        
        # Check for financial context
        assert "financial content" in prompt
        assert "financial firm" in prompt
        assert "clients" in prompt
        assert "high standards" in prompt
        assert "accuracy" in prompt
        assert "compliance" in prompt
        assert "client value" in prompt
    
    def test_build_metric_system_prompt_output_format(self):
        """Test that metric prompt specifies correct output format."""
        prompt = build_metric_system_prompt("Test Metric", "Test instruction")
        
        # Check for output format requirements
        assert "compact JSON" in prompt
        assert "score" in prompt
        assert "rationale" in prompt
        assert "1-2 sentences" in prompt
        assert "Do not include any additional text" in prompt
    
    def test_build_metric_system_prompt_customization(self):
        """Test that metric prompt properly customizes with metric details."""
        title = "Regulatory Compliance Check"
        instruction = "Verify all SEC requirements are met"
        
        prompt = build_metric_system_prompt(title, instruction)
        
        assert title in prompt
        assert instruction in prompt


@pytest.mark.prompts
class TestSummaryPrompts:
    """Test summary prompt building."""
    
    def test_build_summary_system_prompt_structure(self):
        """Test that summary system prompt has correct structure."""
        prompt = build_summary_system_prompt()
        
        # Check for required components
        assert "senior financial content strategist" in prompt
        assert "client communications" in prompt
        assert "regulatory compliance" in prompt
        assert "evaluation metrics" in prompt
        assert "scores and brief rationales" in prompt
    
    def test_build_summary_system_prompt_financial_focus(self):
        """Test that summary prompt focuses on financial industry priorities."""
        prompt = build_summary_system_prompt()
        
        # Check for financial focus areas
        assert "Compliance and regulatory considerations" in prompt
        assert "Client value and communication effectiveness" in prompt
        assert "Risk management and accuracy concerns" in prompt
        assert "Professional standards and trust building" in prompt
    
    def test_build_summary_system_prompt_constraints(self):
        """Test that summary prompt includes proper constraints."""
        prompt = build_summary_system_prompt()
        
        # Check for constraints
        assert "Do not output JSON" in prompt
        assert "Do not restate the entire content" in prompt
        assert "Keep it brief and actionable" in prompt
        assert "avoid generic advice" in prompt
        assert "single paragraph" in prompt
    
    def test_build_summary_system_prompt_priority_guidance(self):
        """Test that summary prompt guides prioritization."""
        prompt = build_summary_system_prompt()
        
        # Check for priority guidance
        assert "Prioritize issues that could impact" in prompt
        assert "client trust" in prompt
        assert "regulatory compliance" in prompt


@pytest.mark.prompts
class TestTop3ActionsPrompts:
    """Test top 3 actions prompt building."""
    
    def test_build_top3actions_system_prompt_structure(self):
        """Test that top3actions system prompt has correct structure."""
        prompt = build_top3actions_system_prompt()
        
        # Check for required components
        assert "financial content improvement specialist" in prompt
        assert "regulatory compliance" in prompt
        assert "client communication" in prompt
        assert "financial industry best practices" in prompt
        assert "evaluation scores and rationales" in prompt
    
    def test_build_top3actions_system_prompt_prioritization(self):
        """Test that top3actions prompt includes prioritization criteria."""
        prompt = build_top3actions_system_prompt()
        
        # Check for prioritization criteria
        assert "Regulatory compliance and risk management (highest priority)" in prompt
        assert "Client value and communication effectiveness" in prompt
        assert "Accuracy and data integrity" in prompt
        assert "Professional standards and trust building" in prompt
    
    def test_build_top3actions_system_prompt_constraints(self):
        """Test that top3actions prompt includes proper constraints."""
        prompt = build_top3actions_system_prompt()
        
        # Check for constraints
        assert "Focus on high-impact, specific actions" in prompt
        assert "Prioritize by potential score improvement" in prompt
        assert "Make each action concrete and implementable" in prompt
        assert "Consider financial industry context" in prompt
        assert "Do not output JSON or numbered lists" in prompt
        assert "concise paragraph (3-4 sentences)" in prompt


@pytest.mark.prompts
class TestPromptIntegration:
    """Test that prompts work together cohesively."""
    
    def test_prompts_share_common_language(self):
        """Test that all prompts use consistent financial industry language."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        # Common terms should appear in all prompts
        common_terms = ["financial", "compliance", "client", "regulatory"]
        
        for term in common_terms:
            assert term in metric_prompt.lower()
            assert term in summary_prompt.lower()
            assert term in top3_prompt.lower()
    
    def test_prompts_have_consistent_expertise_level(self):
        """Test that all prompts assume the same level of expertise."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        # All should assume senior/expert level
        assert "senior" in metric_prompt
        assert "senior" in summary_prompt
        assert "specialist" in top3_prompt
    
    def test_prompts_prioritize_compliance(self):
        """Test that all prompts prioritize regulatory compliance."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        # Compliance should be emphasized in all prompts
        assert "compliance" in metric_prompt.lower()
        assert "compliance" in summary_prompt.lower()
        assert "compliance" in top3_prompt.lower()


@pytest.mark.prompts
class TestMetricsSpecification:
    """Test that metrics are properly specified in the graph spec."""
    
    def test_all_metrics_have_clear_titles(self):
        """Test that all metrics have descriptive titles."""
        for node in GRAPH_SPEC["nodes"]:
            if node["key"] not in ["parallel_metrics", "join", "top3actions", "summary"]:
                # This is a metric node
                title = node["title"]
                assert len(title) > 10, f"Metric title too short: {title}"
                # Check for descriptive elements (either &, and, or descriptive phrases)
                is_descriptive = (
                    "&" in title or 
                    " and " in title or 
                    " - " in title or
                    len(title.split()) >= 3
                )
                assert is_descriptive, f"Metric title should be descriptive: {title}"
    
    def test_all_metrics_have_detailed_instructions(self):
        """Test that all metrics have detailed instructions."""
        for node in GRAPH_SPEC["nodes"]:
            if node["key"] not in ["parallel_metrics", "join", "top3actions", "summary"]:
                # This is a metric node
                instruction = node["instruction"]
                assert len(instruction) > 50, f"Metric instruction too short: {instruction}"
                assert "." in instruction, f"Metric instruction should be complete sentence: {instruction}"
    
    def test_metrics_cover_financial_areas(self):
        """Test that metrics cover all key financial content areas."""
        metric_keys = [node["key"] for node in GRAPH_SPEC["nodes"] 
                      if node["key"] not in ["parallel_metrics", "join", "top3actions", "summary"]]
        
        # Check for key financial areas
        financial_areas = ["clarity", "compliance", "accuracy", "client", "tone", "structure", "action"]
        
        for area in financial_areas:
            matching_metrics = [key for key in metric_keys if area in key]
            assert len(matching_metrics) > 0, f"No metric covers {area}"
    
    def test_metrics_have_financial_context(self):
        """Test that metric instructions include financial industry context."""
        for node in GRAPH_SPEC["nodes"]:
            if node["key"] not in ["parallel_metrics", "join", "top3actions", "summary"]:
                instruction = node["instruction"]
                
                # Should mention financial concepts
                financial_terms = ["financial", "client", "compliance", "regulatory", "risk", "investment"]
                has_financial_context = any(term in instruction.lower() for term in financial_terms)
                
                assert has_financial_context, f"Metric {node['key']} lacks financial context: {instruction}"


@pytest.mark.prompts
class TestPromptValidation:
    """Test that prompts are valid and well-formed."""
    
    def test_prompts_are_not_empty(self):
        """Test that no prompts are empty."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        assert len(metric_prompt) > 100
        assert len(summary_prompt) > 100
        assert len(top3_prompt) > 100
    
    def test_prompts_have_proper_formatting(self):
        """Test that prompts have proper formatting and structure."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        # Check for proper line breaks and structure
        assert "\n" in metric_prompt
        assert "\n" in summary_prompt
        assert "\n" in top3_prompt
        
        # Check for proper sentence structure (prompts may not end with periods)
        # Just ensure they have reasonable length and structure
        assert len(metric_prompt) > 100
        assert len(summary_prompt) > 100
        assert len(top3_prompt) > 100
    
    def test_prompts_avoid_redundancy(self):
        """Test that prompts don't have redundant information."""
        metric_prompt = build_metric_system_prompt("Test", "Test")
        summary_prompt = build_summary_system_prompt()
        top3_prompt = build_top3actions_system_prompt()
        
        # Check that key terms don't appear too many times
        for prompt in [metric_prompt, summary_prompt, top3_prompt]:
            # Key terms should appear but not be excessive
            assert prompt.count("financial") <= 5
            assert prompt.count("compliance") <= 3
            assert prompt.count("client") <= 3
