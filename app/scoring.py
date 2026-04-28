import re
import os

import requests

from app.code_executor import execute_code


def llm_judge(prompt: str, response: str, expected: str) -> tuple[float, dict]:
    timeout = int(os.getenv("JUDGE_TIMEOUT_SECONDS", "300"))
    judge_prompt = f"""
You are an evaluator.

Given:
Prompt: {prompt}
Expected Answer: {expected}
Model Response: {response}

Score the response from 1 to 5:
1 = completely wrong
5 = perfect answer

Only return a number.
"""

    try:
        res = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3", "prompt": judge_prompt, "stream": False},
            timeout=timeout,
        )
        text = res.json().get("response", "").strip()

        for ch in text:
            if ch in "12345":
                numeric = float(ch)
                return numeric / 5.0, {
                    "judge_raw_score": numeric,
                    "judge_response": text,
                }

        return 0.0, {"judge_raw_score": 0, "judge_response": text}
    except Exception as exc:
        print("Ollama judge error:", exc)
        return 0.0, {"error": str(exc)}


def exact_match(predicted: str, expected: str) -> float:
    if not predicted or not expected:
        return 0.0

    def normalize(text: str) -> str:
        text = text.strip().lower()
        text = re.sub(r"[^\w\s]", "", text)
        text = re.sub(r"\s+", " ", text)
        return text

    pred = normalize(predicted)
    exp = normalize(expected)

    if pred == exp:
        return 1.0

    pred_tokens = pred.split()
    exp_tokens = exp.split()

    if pred in exp or exp in pred:
        return 1.0

    if pred_tokens and exp_tokens:
        if pred_tokens[-1] == exp_tokens[-1]:
            return 1.0

    return 0.0


def code_score(response: str, test_cases: list[dict]) -> tuple[float, dict]:
    execution = execute_code(response, test_cases)
    total = execution.get("total", 0)
    passed = execution.get("passed", 0)

    if total == 0:
        return 0.0, execution

    return passed / total, execution
