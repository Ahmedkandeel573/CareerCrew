"""
llm_schemas.py: strict-safe output models for the Interview Coach LLM calls.

Rules (spec section 9.4): inherit StrictBase, no dict fields, no size limits,
optional values are `X | None` with no default.
"""

from typing import Literal

from schemas.base import StrictBase


class PlannedQuestion(StrictBase):
    kind: Literal["technical", "behavioral", "role"]
    question: str


class QuestionPlanOut(StrictBase):
    questions: list[PlannedQuestion]


class AnswerEvalOut(StrictBase):
    relevance: int
    depth: int
    structure: int
    evidence: int
    feedback: str
    better_answer_outline: list[str]
    needs_follow_up: bool
    follow_up_question: str | None