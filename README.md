# Financial Content Scorecard

A sophisticated content evaluation system specifically designed for financial firms to analyze content before sending it to clients. This system evaluates content across 7 key dimensions critical for financial industry communications.

## 🎯 Purpose

This tool helps financial professionals ensure their client communications meet high standards for:
- **Regulatory Compliance** - SEC, FINRA, and industry best practices
- **Client Value** - Clear, actionable insights that benefit clients
- **Professional Standards** - Trust-building, accurate, and well-structured content
- **Risk Management** - Proper disclosures and balanced information

## 🏗️ Architecture

The system uses LangGraph to orchestrate parallel evaluation of content across multiple dimensions, then synthesizes results into actionable insights.

### Graph Structure
```
parallel_metrics → [clarity, compliance, accuracy, client_focus, professional_tone, structure, actionability] → join → top3actions → summary → END
```

## 📊 Evaluation Metrics

### 1. **Financial Clarity & Accessibility** (9-10 scale)
- Assesses how clearly complex financial concepts are explained
- Evaluates use of plain language and avoidance of unnecessary jargon
- Ensures content is accessible to target client sophistication level

### 2. **Regulatory Compliance & Risk Disclosure** (9-10 scale)
- Checks adherence to financial regulatory requirements
- Verifies proper risk disclosures and disclaimers
- Ensures compliance with SEC, FINRA, and other relevant regulations

### 3. **Financial Accuracy & Data Integrity** (9-10 scale)
- Assesses factual accuracy of financial information and calculations
- Checks for current/relevant data and proper sourcing
- Verifies performance claims are substantiated

### 4. **Client-Centric Value Proposition** (9-10 scale)
- Evaluates how well content addresses client needs and goals
- Assesses whether benefits are clearly articulated from client perspective
- Checks for personalized insights and actionable recommendations

### 5. **Professional Tone & Trust Building** (9-10 scale)
- Assesses tone that conveys expertise, reliability, and trustworthiness
- Evaluates balance between confidence and humility
- Ensures consistency with firm's brand voice

### 6. **Logical Structure & Executive Summary** (9-10 scale)
- Judges logical flow and organization of financial content
- Checks for clear executive summary and logical progression
- Evaluates appropriate use of headings and visual aids

### 7. **Actionable Insights & Next Steps** (9-10 scale)
- Evaluates whether content provides clear, actionable next steps
- Assesses if recommendations are specific and implementable
- Checks for clear calls-to-action and follow-up guidance

## 🚀 Quick Start

### Prerequisites
```bash
pip install -r requirements.txt
```

### Environment Setup
```bash
export OPENAI_API_KEY="your-api-key-here"
```

### Basic Usage
```bash
# Evaluate content from command line
python main.py "Your financial content here"

# Or run the comprehensive test suite
python test_financial_analysis.py
```

### MCP Server Usage
```bash
cd mcp
python mcp_server.py
```

## 📝 Example Output

```json
{
  "scores": {
    "clarity": {"score": 8, "rationale": "Good use of plain language, but some technical terms could be better explained."},
    "compliance": {"score": 9, "rationale": "Proper risk disclosures and regulatory compliance maintained throughout."},
    "accuracy": {"score": 9, "rationale": "Financial data is current and properly sourced with clear timeframes."},
    "client_focus": {"score": 8, "rationale": "Addresses client concerns well, but could be more personalized."},
    "professional_tone": {"score": 9, "rationale": "Balanced tone that builds trust while maintaining expertise."},
    "structure": {"score": 7, "rationale": "Logical flow but executive summary could be more prominent."},
    "actionability": {"score": 8, "rationale": "Clear next steps provided, though some recommendations could be more specific."}
  },
  "average": 8.29,
  "top3actions": "Prioritize enhancing the executive summary visibility, add more specific client personalization examples, and provide more detailed implementation steps for recommendations.",
  "summary": "Strong financial content with excellent compliance and accuracy. Key areas for improvement include enhancing the executive summary prominence and adding more client-specific personalization to increase engagement and actionability."
}
```

## 🔧 Customization

### Adding New Metrics
Edit `src/graph/spec.py` to add new evaluation dimensions:

```python
{
    "key": "new_metric",
    "title": "New Metric Title",
    "instruction": "Detailed evaluation criteria..."
}
```

### Modifying Prompts
Edit `src/utils/prompts.py` to adjust evaluation criteria and scoring guidelines.

### Changing Graph Flow
Modify the `edges` section in `src/graph/spec.py` to change evaluation sequence.

## 🧪 Testing

The system includes comprehensive test cases covering:
- High-quality financial content
- Content with compliance issues
- Technical but unclear content
- Client-focused but poorly structured content

Run tests with:
```bash
python test_financial_analysis.py
```

## 📋 Best Practices

### For Financial Content Creators
1. **Start with an executive summary** - Make key points immediately clear
2. **Use plain language** - Explain complex concepts simply
3. **Include proper disclaimers** - Always add risk disclosures
4. **Be specific** - Provide concrete examples and actionable steps
5. **Consider your audience** - Match sophistication level to client needs

### For Compliance Officers
1. **Review risk disclosures** - Ensure all material risks are disclosed
2. **Check performance claims** - Verify all statements are substantiated
3. **Validate regulatory language** - Use approved disclaimer templates
4. **Maintain audit trail** - Document all content reviews

## 🤝 Contributing

This system is designed to be easily extensible. Key areas for contribution:
- Additional financial industry-specific metrics
- Enhanced compliance checking algorithms
- Integration with regulatory databases
- Custom scoring algorithms for specific use cases

## 📄 License

[Add your license information here]

## 🆘 Support

For questions or issues, please refer to the test cases in `test_financial_analysis.py` or review the graph specification in `src/graph/spec.py`.
