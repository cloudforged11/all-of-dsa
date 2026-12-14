# 📚 All of DSA: AI Agent for Learning Data Structures & Algorithms

An AI agent that explains DSA concepts, animates algorithms step by step, and writes code that is tested before it is shown.

**Live demo:** https://all-of-dsa-anws7eirjzlet7zzhjlbtw.streamlit.app/

![demo](demo.gif)

## What it does
- Explains concepts using my own written notes (RAG with ChromaDB)
- Animates Bubble Sort, Binary Search and BFS from real execution logs
- Writes Python code and verifies it with tests before showing it (run locally; disabled in the public demo for safety)

## How it works
The LLM is an agent: for each question it decides which tools to call.

| Tool | Purpose |
|---|---|
| `search_notes` | Retrieves from my notes (ChromaDB) |
| `visualize` | Runs the algorithm, records every step as JSON, and generates an animation |
| `run_code` | Executes generated code against assert tests; the agent fixes failures and retries |

Animations come from real algorithm runs, not LLM-generated drawings, so they are always correct.

## Tech stack
Python, Groq API (open-source models), ChromaDB, Streamlit, plain JS for animations. Agent loop written from scratch, no framework.

## Evaluation
Tested on 30 questions for correct tool choice: **29/30 on first run (tool-choice accuracy). Hardening the checks and re-running**. Includes negative tests (unsupported algorithms, small talk).
Handled failures: invalid tool-call formats (retry), rate limits (model fallback).

## Limitations
- Only 3 algorithms are animated so far
- The public demo shares a free API quota, so it may hit rate limits
- `run_code` is disabled online; it needs sandboxing first

## Run locally
    git clone https://github.com/cloudforged11/all-of-dsa
    cd all-of-dsa
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    # create .env with GROQ_API_KEY=your_key and ENABLE_RUN_CODE=true
    streamlit run app.py

## What I learned
- Writing an agent loop and tool calling by hand
- Making a small model's tool calls reliable (retries, strict prompts)
- Evaluating an agent, not just building it