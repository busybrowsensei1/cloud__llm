# 5-Slide Presentation Content

## Slide 1: Title and Problem Statement

**Title:** LLM Evaluation Framework with Automated Benchmark Suite

**Problem**
- Choosing an LLM only by marketing claims is unreliable.
- Different models behave differently on factual QA, reasoning, code, and summarization.
- Teams need an objective way to compare models before adoption.

**Project Goal**
- Build a platform that runs standardized benchmarks against any LLM endpoint.
- Generate a structured scorecard and PDF report for easy comparison.

## Slide 2: System Architecture

**Main Components**
- Benchmark Store: stores benchmark datasets in PostgreSQL
- Eval Runner: sends prompts to the model endpoint and collects outputs
- Scoring Engine: evaluates outputs using different scoring methods
- Report API: returns JSON scorecards and PDF reports

**Workflow**
1. Load benchmark questions/tasks into the database
2. Call the selected model endpoint
3. Score each response automatically
4. Save results and generate reports

## Slide 3: Benchmark Suite and Evaluation Methods

**Benchmark Coverage**
- 200 factual QA
- 50 reasoning tasks
- 50 code tasks
- 50 summarization tasks

**Evaluation Methods**
- Factual QA: exact match
- Reasoning: exact match on final answer
- Code: execute generated Python function with unit tests
- Summary: LLM-as-judge on a 1-5 scale

**Extra Feature**
- caching prevents repeated evaluation cost for the same model and benchmark

## Slide 4: Implementation and Demo

**Tech Stack**
- FastAPI
- PostgreSQL
- Python
- Docker
- Kubernetes
- ReportLab
- Ollama for local models

**Demo Flow**
- run evaluation for `phi3`
- run evaluation for `tinyllama`
- show JSON scorecard
- show generated PDF report
- compare category-wise performance

## Slide 5: Results, Advantages, and Future Work

**Advantages**
- objective model comparison
- reusable benchmark suite
- local model support without paid API keys
- automated report generation

**Current Limitations**
- summary judge depends on a local judge model
- code execution needs stronger sandboxing

**Future Work**
- add async job queue
- add multi-model comparison dashboard
- add benchmark versioning
- improve security and isolation
