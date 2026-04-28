import os

import requests


def build_prompt(task_type: str, prompt: str) -> str:
    if task_type == "factual":
        return f"""
{prompt}

Answer in ONE word or short phrase.
Do NOT explain.
Do not add any explanation, prefix, or extra text.
Only output the answer.
""".strip()

    if task_type == "reasoning":
        return f"""
{prompt}

Solve the problem carefully.
Return only the final answer.
Do not show steps.
""".strip()

    if task_type == "summary":
        return f"""
Summarize the following passage in one or two concise sentences.
Return only the summary.

Passage:
{prompt}
""".strip()

    if task_type == "code":
        return f"""
{prompt}

Return plain Python code only.
Requirements:
- Define exactly one Python function that solves the task.
- Do not include markdown fences.
- Do not include explanations before or after the code.
- Do not read from input() and do not print example usage.
- The function must return the result so it can be called by automated tests.
- Use standard Python only.
""".strip()

    return prompt


def call_model(provider: str, model_name: str, prompt: str, task_type: str) -> str:
    final_prompt = build_prompt(task_type, prompt)
    timeout = int(os.getenv("MODEL_TIMEOUT_SECONDS", "300"))

    try:
        if provider == "ollama":
            res = requests.post(
                "http://localhost:11434/api/generate",
                json={"model": model_name, "prompt": final_prompt, "stream": False},
                timeout=timeout,
            )
            return res.json().get("response", "")

        if provider == "custom":
            res = requests.post(
                model_name,
                json={"prompt": final_prompt},
                timeout=timeout,
            )
            return res.json().get("response", "")

        # if provider == "openai":
        #     from openai import OpenAI

        #     client = OpenAI()
        #     completion = client.chat.completions.create(
        #         model=model_name,
        #         messages=[{"role": "user", "content": final_prompt}],
        #     )
        #     return completion.choices[0].message.content

        # if provider == "anthropic":
        #     import os
        #     from anthropic import Anthropic

        #     client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
        #     message = client.messages.create(
        #         model=model_name,
        #         max_tokens=2048,
        #         messages=[{"role": "user", "content": final_prompt}],
        #     )
        #     return "".join(
        #         block.text for block in message.content if getattr(block, "text", None)
        #     )

        return "ERROR: Unsupported provider"
    except Exception as exc:
        print("Model call error:", exc)
        return "ERROR"
