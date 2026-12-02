"""
llm_client.py: the Interview Coach's own LLM access (self-contained).

One public function: structured_call(role, schema, system, user).
Tests replace it with a stub, so no test ever calls Groq.

Roles (spec section 6):
    planner  -> openai/gpt-oss-20b   (fallback openai/gpt-oss-120b), temperature 0.6
    scorer   -> openai/gpt-oss-120b  (fallback qwen/qwen3.8-27b),   temperature 0
"""

import os
from typing import TypeVar

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from pydantic import BaseModel

load_dotenv()

T = TypeVar("T", bound=BaseModel)

ROLES = {
    "planner": {
        "models": ["openai/gpt-oss-20b", "openai/gpt-oss-120b"],
        "temperature": 0.6,
        "reasoning_effort": "low",
    },
    "scorer": {
        "models": ["openai/gpt-oss-120b", "qwen/qwen3.8-27b"],
        "temperature": 0.0,
        "reasoning_effort": "low",
    },
}


class LLMUnavailableError(RuntimeError):
    """Every model for this role failed. The agent catches this and uses its fallback."""


def _build(model_id: str, temperature: float, reasoning_effort: str):
    kwargs = {"temperature": temperature}
    if model_id.startswith("openai/gpt-oss"):
        kwargs["reasoning_effort"] = reasoning_effort
    return init_chat_model(f"groq:{model_id}", **kwargs)


def structured_call(role: str, schema: type[T], system: str, user: str) -> T:
    """One strict structured call. Tries the main model, then the fallback."""
    if role not in ROLES:
        raise ValueError(f"Unknown role '{role}'. Known roles: {list(ROLES)}")
    if not os.getenv("GROQ_API_KEY"):
        raise LLMUnavailableError("GROQ_API_KEY is not set")

    config = ROLES[role]
    errors: list[str] = []

    for model_id in config["models"]:
        try:
            llm = _build(model_id, config["temperature"], config["reasoning_effort"])
            structured = llm.with_structured_output(schema, method="json_schema", strict=True)
            result = structured.invoke([("system", system), ("user", user)])
            if isinstance(result, schema):
                return result
            return schema.model_validate(result)
        except Exception as exc:  # 429, timeout, model removed, bad output: try the next model
            errors.append(f"{model_id}: {type(exc).__name__}: {exc}")

    raise LLMUnavailableError("; ".join(errors))