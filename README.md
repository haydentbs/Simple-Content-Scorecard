## Content Scorecard (LangGraph + LangChain)

Minimal, readable agentic flow that scores content across five principles. The
graph is defined declaratively so it’s easy to visualize and change.

### Setup
1. Python 3.10+
2. Install deps:
```bash
pip install -r requirements.txt
```
3. Set your OpenAI key (copy `.env.example` to `.env` or export):
```bash
export OPENAI_API_KEY=YOUR_KEY
```

### Run
```bash
python main.py "Your content to evaluate goes here."
```
Or run without args to be prompted for input.

### Output
Prints a JSON of per-metric scores and rationales, plus an overall average.

### Editing and visualizing the graph

The evaluation graph is defined in `src/graph/spec.py` via `GRAPH_SPEC`:

- Edit `nodes` to add/remove metrics (each node has `key`, `title`, and `instruction`).
- Edit `edges` to control the explicit flow between nodes. Use the literal string `END` as a terminal target.
- Optionally change `entry` to set the starting node.

To visualize the current flow as a Mermaid diagram, run:

```python
from graph import visualize
print(visualize())
```

Paste the output into a Mermaid renderer to see the graph.

### Use with LangGraph Studio

This project is ready to run with LangGraph Studio for local inspection of threads, state, and step-by-step execution.

1) Install the CLI (and in-memory store):

```bash
pip install -U "langgraph-cli[inmem]"
```

2) Start the local dev server in this repo root:

```bash
langgraph dev
```

If you are using Safari, run with a tunnel:

```bash
langgraph dev --tunnel
```

You should see logs like:

```
Ready!
* API: http://localhost:2024
* Docs: http://localhost:2024/docs
* LangGraph Studio Web UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

Alternatively, open Studio directly at:

```
https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
```

Notes:
- The app exposes the compiled graph as `app` in `graph.py`, and uses an in-memory checkpointer so threads persist during the dev session.
- To disable LangSmith tracing for local dev, set `LANGSMITH_TRACING=false` in your `.env`.

Reference: "Use LangGraph Studio" guide in LangGraph docs.

### Use with MCP Inspector

This repo includes a minimal MCP stdio server exposing a `generate_feedback` tool via `mcp/mcp_server.py` (implemented with FastMCP). You can test and debug it using MCP Inspector.

Prereqs:
- Node.js 18+ (Inspector runs via `npx`)
- Python deps installed (see Setup above)
- `OPENAI_API_KEY` set in your shell or `.env`

Quick start (run Inspector directly against the server entry):

```bash
npx @modelcontextprotocol/inspector python mcp/mcp_server.py
```

If you need to pass environment variables explicitly:

```bash
npx @modelcontextprotocol/inspector -e OPENAI_API_KEY=$OPENAI_API_KEY -- python mcp/mcp_server.py
```

Using the included config file:

```bash
npx @modelcontextprotocol/inspector --config mcp/mcp_config.json --server content-scorecard
```

Then open the Inspector UI at `http://localhost:6274`.

Notes:
- The MCP server exposes a single tool `generate_feedback(content: string)` that returns scores, rationales, an average, and summary.
- The server runs over stdio and does not expose resources or prompts.
- If you prefer, you can add `"env"` to `mcp/mcp_config.json` to set keys for Inspector sessions.
