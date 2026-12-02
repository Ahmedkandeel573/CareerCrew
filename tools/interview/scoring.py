from schemas.interview import AnswerScore


def score_answer(
    relevance: int,
    depth: int,
    structure: int,
    evidence: int,
    feedback: str,
    better_answer_outline: list[str],
) -> AnswerScore:
    """
    Validate and build a structured interview answer score.
    Each scoring dimension must be between 1 and 5.
    """
    return AnswerScore(
        relevance=relevance,
        depth=depth,
        structure=structure,
        evidence=evidence,
        feedback=feedback,
        better_answer_outline=better_answer_outline,
    )


def calculate_overall_score(score: AnswerScore) -> float:
    """Calculate the average score across the four dimensions."""
    dimensions = [
        score.relevance,
        score.depth,
        score.structure,
        score.evidence,
    ]

    return round(sum(dimensions) / len(dimensions), 2)