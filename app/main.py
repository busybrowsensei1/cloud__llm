from collections import defaultdict
from contextlib import closing
import re

from fastapi import FastAPI
from fastapi.responses import FileResponse
from tqdm import tqdm

from app import models
from app.db import Base, SessionLocal, engine
from app.models import Benchmark, Result
from app.report import generate_pdf_report
from app.runner import call_model
from app.schemas import EvalRunRequest, ResultItem, ScorecardResponse
from app.scoring import code_score, exact_match, llm_judge

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"msg": "LLM Eval running"}


def _build_scorecard(db, provider: str, model_name: str, fresh_results: int = 0) -> dict:
    results = db.query(Result).filter_by(provider=provider, model_name=model_name).all()
    if not results:
        return {"error": "No results found for this model"}

    benchmarks = db.query(Benchmark).all()
    bench_map = {benchmark.id: benchmark for benchmark in benchmarks}
    category_scores = defaultdict(list)
    result_items = []

    for record in results:
        benchmark = bench_map.get(record.benchmark_id)
        if not benchmark:
            continue

        category_scores[benchmark.type].append(record.score)
        result_items.append(
            ResultItem(
                benchmark_id=record.benchmark_id,
                benchmark_type=benchmark.type,
                prompt=record.prompt or benchmark.prompt,
                expected=record.expected or benchmark.expected,
                response=record.response,
                score=record.score,
                scoring_method=record.scoring_method or "unknown",
                score_details=record.score_details or {},
            ).model_dump()
        )

    total = len(result_items)
    category_summary = {
        category: {
            "count": len(scores),
            "avg_score": sum(scores) / len(scores),
        }
        for category, scores in category_scores.items()
    }

    return ScorecardResponse(
        provider=provider,
        model_name=model_name,
        total_tests=total,
        average_score=sum(item["score"] for item in result_items) / total,
        cached_results=max(total - fresh_results, 0),
        fresh_results=fresh_results,
        categories=category_summary,
        results=result_items,
    ).model_dump()


@app.post("/run")
def run_eval(request: EvalRunRequest):
    with closing(SessionLocal()) as db:
        benchmarks = db.query(Benchmark).all()
        if not benchmarks:
            return {"error": "No benchmarks found in DB"}

        fresh_results = 0
        total_benchmarks = len(benchmarks)
        progress = tqdm(
            benchmarks,
            desc=f"Evaluating {request.provider}/{request.model_name}",
            unit="benchmark",
        )

        for index, benchmark in enumerate(progress, start=1):
            existing = db.query(Result).filter_by(
                provider=request.provider,
                model_name=request.model_name,
                benchmark_id=benchmark.id,
            ).first()
            if existing:
                progress.set_postfix(
                    completed=index,
                    remaining=total_benchmarks - index,
                    cached="yes",
                )
                continue

            response = call_model(
                request.provider,
                request.model_name,
                benchmark.prompt,
                benchmark.type,
            )

            score = 0.0
            scoring_method = "unsupported"
            score_details = {}

            if benchmark.type in ["factual", "reasoning"]:
                score = exact_match(response, benchmark.expected)
                scoring_method = "exact_match"
            elif benchmark.type == "summary":
                score, score_details = llm_judge(
                    benchmark.prompt,
                    response,
                    benchmark.expected,
                )
                scoring_method = "llm_judge"
            elif benchmark.type == "code":
                score, score_details = code_score(response, benchmark.test_cases or [])
                scoring_method = "code_execution"

            db.add(
                Result(
                    provider=request.provider,
                    model_name=request.model_name,
                    benchmark_id=benchmark.id,
                    prompt=benchmark.prompt,
                    expected=benchmark.expected,
                    response=response,
                    score=score,
                    scoring_method=scoring_method,
                    score_details=score_details,
                )
            )
            fresh_results += 1
            progress.set_postfix(
                completed=index,
                remaining=total_benchmarks - index,
                cached="no",
            )

        db.commit()
        return {
            "status": "Evaluation completed with scoring",
            "provider": request.provider,
            "model_name": request.model_name,
            "fresh_results": fresh_results,
            "cached_results": len(benchmarks) - fresh_results,
        }


@app.get("/report/{provider}/{model_name}")
def generate_report(provider: str, model_name: str):
    with closing(SessionLocal()) as db:
        return _build_scorecard(db, provider, model_name)


@app.get("/report")
def generate_report_query(provider: str, model_name: str):
    with closing(SessionLocal()) as db:
        return _build_scorecard(db, provider, model_name)


@app.get("/report/pdf/{provider}/{model_name}")
def generate_pdf(provider: str, model_name: str):
    with closing(SessionLocal()) as db:
        report_data = _build_scorecard(db, provider, model_name)

    if "error" in report_data:
        return report_data

    safe_model_name = re.sub(r"[^A-Za-z0-9_.-]+", "_", model_name)
    filename = f"{provider}_{safe_model_name}_report.pdf"
    generate_pdf_report(filename, report_data)
    return FileResponse(filename, media_type="application/pdf", filename=filename)


@app.get("/report/pdf")
def generate_pdf_query(provider: str, model_name: str):
    return generate_pdf(provider, model_name)
