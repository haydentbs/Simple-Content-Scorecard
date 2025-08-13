## Content Scorecard (LangGraph + LangChain)

Minimal, readable agentic flow that scores content across five principles in sequence:
- Clarity & Readability
- Audience Relevance & Engagement
- Structure & Key Messages
- Credibility & Accuracy
- Tone, Ethics & Professionalism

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
