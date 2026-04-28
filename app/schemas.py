from typing import Any

from pydantic import BaseModel, Field


class EvalRunRequest(BaseModel):
    provider: str = Field(..., examples=["ollama", "openai", "anthropic", "custom"])
    model_name: str = Field(..., description="Model id or endpoint URL for custom provider")


class ResultItem(BaseModel):
    benchmark_id: int
    benchmark_type: str
    prompt: str
    expected: str
    response: str
    score: float
    scoring_method: str
    score_details: dict[str, Any] = Field(default_factory=dict)


class ScorecardResponse(BaseModel):
    provider: str
    model_name: str
    total_tests: int
    average_score: float
    cached_results: int = 0
    fresh_results: int = 0
    categories: dict[str, Any]
    results: list[ResultItem]
