# News Analyzer — 3-Agent AI Pipeline

## What it does

It automatically fetches a financial news article from RSS feeds, then runs it through 3 AI agents that decide whether it's relevant, extract sentiment and facts, and produce a short summary for the reader.

## How it works

```
Scraper (RSS) → input cleaning → Agent 1 (Checker: is it about finance?)
   → Agent 2 (Interpreter: sentiment + facts) → Agent 3 (Writer: summary)
```

## Tech stack

- Python
- Anthropic API (Claude Haiku)
- feedparser
- requests
- python-dotenv

## Key features

- **Agent chaining** — each agent's output feeds into the next
- **Input guardrail** — the Checker filters out non-financial articles before they reach the rest of the pipeline
- **Error handling** — every API call is wrapped in try/except, so a failure stops the pipeline safely instead of crashing
- **Controlled output** — agents are prompted to return plain text, no markdown formatting
- **Input cleaning** — URLs are stripped from scraped titles before analysis

## How to run

```bash
git clone https://github.com/Jagne25/news-analyzer.git
cd news-analyzer
pip install -r requirements.txt
```

Create a `.env` file with your API key:

```
ANTHROPIC_API_KEY=your_key_here
```

Then run:

```bash
python main.py
```

**Note:** the API key is loaded from `.env` and is never hardcoded in the source.
