# Autonomous Multi-Agent Deep Research Pipeline

An applied multi-agent research engine built to automate literature reviews, source verification, and structured report synthesis across web and local document corpora.

## System Architecture
1. **Planner Agent:** Decomposes complex research queries into targeted, non-overlapping sub-questions.
2. **Parallel Crawler & Context Filter:** Scrapes web sources and local documents (PDF, Markdown, CSV) concurrently, filtering passages by relevance before context injection.
3. **Publisher Agent:** Aggregates verified findings into citation-backed Markdown and PDF reports.

## Custom Implementation Highlights
- **Programmatic Research Runner (`run_domain_research.py`):** Configured an asynchronous execution wrapper for automated technical literature benchmarking and local artifact export (`sample_outputs/`).
- **Multi-Provider LLM Support:** Configurable across OpenAI, local Ollama endpoints, and custom OpenAI-compatible inference servers.


## Quickstart
```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
export TAVILY_API_KEY="your-key"

# Run programmatic literature review
python run_domain_research.py
