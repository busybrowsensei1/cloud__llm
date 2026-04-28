# LLM Evaluation Framework

This project is a cloud-style evaluation platform for benchmarking large language models. It runs a standardized benchmark suite against any supported LLM endpoint, scores the outputs automatically, stores results in PostgreSQL, and generates both JSON scorecards and PDF reports.

## Project Goal

The goal is to help teams compare LLMs objectively before adoption.

The platform evaluates models on:
- factual question answering
- reasoning problems
- code generation tasks
- summarization tasks

## Features

- FastAPI backend for running evaluations and serving reports
- PostgreSQL storage for benchmarks and evaluation results
- Benchmark suite with `200 factual`, `50 reasoning`, `50 code`, and `50 summary` tasks in [benchmarks3](/d:/acad2/cloud/llm/llm-eval/benchmarks3)
- Exact match scoring for factual and reasoning tasks
- LLM-as-judge scoring for summarization
- Code execution scoring with unit tests for code tasks
- Result caching by `provider + model_name + benchmark_id`
- JSON scorecard API
- Styled PDF scorecard report
- Docker and Kubernetes deployment files
- Local model support through Ollama
- Custom endpoint support for self-hosted models

## Architecture

The system is organized into four main parts:

1. Benchmark Store
Stores benchmark items in PostgreSQL with prompt, expected answer, metadata, and unit tests for code tasks.

2. Eval Runner
Builds task-specific prompts, sends requests to an LLM endpoint, and records the raw model responses.

3. Scoring Engine
Applies exact match, LLM-as-judge, or code execution scoring depending on benchmark type.

4. Report API
Aggregates results into a structured scorecard and also generates a PDF report.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Kubernetes
- ReportLab
- Ollama

Optional providers:
- OpenAI
- Anthropic
- Custom HTTP API

## Folder Structure

```text
app/
  main.py
  runner.py
  scoring.py
  code_executor.py
  report.py
  models.py
  db.py
  schemas.py
benchmarks3/
  factual.json
  reasoning.json
  code.json
  summary.json
scripts/
  load_benchmarks.py
k8s/
  api-deployment.yaml
  api-service.yaml
  postgres-deployment.yaml
  postgres-service.yaml
```

## Evaluation Methods

### Factual QA

- input: factual question
- scoring: normalized exact match
- example: `Washington` and `George Washington` are treated as equivalent

### Reasoning

- input: numerical or logical reasoning problem
- scoring: exact match on the final answer

### Code

- input: programming task
- scoring: generated Python function is executed against stored unit tests
- final score: `passed_tests / total_tests`

### Summarization

- input: passage to summarize
- scoring: local LLM judge scores the answer from `1-5`
- stored score: normalized to `0.0-1.0`

## Benchmark Coverage

- factual: 200
- reasoning: 50
- code: 50
- summary: 50

## Running Locally

This project can be demonstrated fully with local models, so OpenAI and Anthropic API keys are not required.

### 1. Install dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Start PostgreSQL

```powershell
docker compose up -d db
```

### 3. Configure environment variables

Use `.env.example` as reference. For local-only usage, the important values are:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/llm_eval
MODEL_TIMEOUT_SECONDS=300
JUDGE_TIMEOUT_SECONDS=300
```

### 4. Pull local Ollama models

```powershell
ollama pull tinyllama
ollama pull phi3
ollama pull llama3
```

`llama3` is useful as a local judge model for summarization.

### 5. Load benchmarks into PostgreSQL

```powershell
$env:BENCHMARK_DIR="benchmarks3"
python scripts/load_benchmarks.py
```

### 6. Start the FastAPI app

```powershell
uvicorn app.main:app --reload
```

## Running Evaluations

Open the FastAPI Swagger UI:

`http://127.0.0.1:8000/docs`

Use the `POST /run` endpoint from the docs page.

### Evaluate a local Ollama model

You can replace `phi3` with:
- `phi3`
- `tinyllama`
- `llama3`
- any other model returned by `ollama list`

In the Swagger request body, use values like:
- `provider = ollama`
- `model_name = phi3`

### Why the Ollama URL stays the same

All local Ollama models use the same base endpoint:

`http://localhost:11434/api/generate`

The selected model changes through the request body field:

```json
{
  "model": "phi3",
  "prompt": "...",
  "stream": false
}
```

So:
- same URL
- different `model_name`
- different evaluated model

### Evaluate a custom local endpoint

If you have your own local server that accepts:

```json
{"prompt": "..."}
```

and returns:

```json
{"response": "..."}
```

then use the same `POST /run` endpoint in Swagger with:
- `provider = custom`
- `model_name = http://localhost:5000/generate`

## Report Endpoints

### JSON scorecard

Use Swagger docs or open directly in the browser:

`GET /report/{provider}/{model_name}`

### PDF scorecard

Use Swagger docs or open directly in the browser:

`GET /report/pdf/{provider}/{model_name}`

The PDF report includes:
- model/provider summary
- total benchmark count
- average score
- category-wise breakdown
- sample benchmark outputs
- overall performance rating

## Caching Behavior

To avoid repeated API cost and repeated inference:

- results are cached per `provider + model_name + benchmark_id`
- rerunning the same model skips already-scored items
- different models get separate scorecards

## Demo Flow

For the project demo, a clean flow is:

1. Explain the benchmark categories and architecture.
2. Show the benchmark dataset in [benchmarks3](/d:/acad2/cloud/llm/llm-eval/benchmarks3).
3. Run evaluation for one local model such as `phi3`.
4. Run evaluation for another local model such as `tinyllama`.
5. Open the JSON report and PDF report to compare results.

## Deliverables Checklist

- benchmark suite created
- PostgreSQL storage implemented
- evaluation runner implemented
- three scoring methods implemented
- JSON scorecard report implemented
- PDF report implemented
- caching implemented
- Docker files added
- Kubernetes manifests added
- local model support added through Ollama

## Limitations

- summarization scoring currently depends on a local judge model
- code execution runs locally and is not fully sandboxed
- there is no background queue for very long evaluations
- database migrations are not yet managed with Alembic

## Suggested Future Improvements

- add Alembic migrations
- add authentication and project-level access control
- add a compare endpoint for multiple models
- add asynchronous evaluation jobs
- improve code execution isolation
- add benchmark versioning

## Security Note

If a real API key was ever stored in `.env`, rotate it and remove it from shared materials.
