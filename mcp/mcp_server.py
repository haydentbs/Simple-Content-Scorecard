from typing import Any, Dict
import sys
import os

# Add parent directory to path so we can import graph
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.server.fastmcp import FastMCP


# Minimal MCP stdio server exposing a single tool: generate_feedback
mcp = FastMCP("content-scorecard")


@mcp.tool()
def generate_feedback(content: str) -> Dict[str, Any]:
    """Generate metric feedback for the given content. Returns scores and average."""
    from graph import run  # Local import to avoid import-time side effects for MCP startup

    result = run(content)
    # Expected shape: { "scores": {metric_key: {score:int, rationale:str}}, "average": float }
    return result


if __name__ == "__main__":
    # Runs a stdio MCP server; no resources or prompts are registered
    mcp.run()


