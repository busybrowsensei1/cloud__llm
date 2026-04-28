import ast
import json
import os
import subprocess
import tempfile


def _strip_code_fences(code: str) -> str:
    cleaned = code.strip()
    if cleaned.startswith("```"):
        lines = cleaned.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        cleaned = "\n".join(lines).strip()
    return cleaned


def _first_function_name(code: str) -> str | None:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return None

    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            return node.name
    return None


def _build_test_harness(code: str, test_cases: list[dict]) -> str:
    function_name = _first_function_name(code)
    if not function_name:
        raise ValueError("No Python function found in model response")

    return f"""
import json

{code}

TEST_CASES = {repr(test_cases)}
FUNCTION_NAME = "{function_name}"

target = globals()[FUNCTION_NAME]
results = []

for case in TEST_CASES:
    args = case.get("input", [])
    expected = case.get("output")
    if not isinstance(args, list):
        args = [args]
    actual = target(*args)
    results.append({{
        "input": args,
        "expected": expected,
        "actual": actual,
        "passed": actual == expected
    }})

passed = sum(1 for item in results if item["passed"])
print(json.dumps({{
    "function_name": FUNCTION_NAME,
    "passed": passed,
    "total": len(results),
    "results": results
}}, default=str))
""".strip()


def execute_code(code: str, test_cases: list[dict]) -> dict:
    cleaned_code = _strip_code_fences(code)

    try:
        script = _build_test_harness(cleaned_code, test_cases or [])
        with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp:
            tmp.write(script.encode())
            tmp_filename = tmp.name

        result = subprocess.run(
            ["python", tmp_filename],
            capture_output=True,
            text=True,
            timeout=5,
        )
        os.remove(tmp_filename)

        if result.returncode != 0:
            return {
                "passed": 0,
                "total": len(test_cases or []),
                "results": [],
                "error": result.stderr.strip() or "Execution failed",
            }

        return json.loads(result.stdout.strip())
    except Exception as exc:
        print("Execution error:", exc)
        return {
            "passed": 0,
            "total": len(test_cases or []),
            "results": [],
            "error": str(exc),
        }
