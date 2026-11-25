from typing import Any

from schemas.job import JobAnalysis
from schemas.profile import CandidateProfile


def search_question_bank(
    job: JobAnalysis,
    profile: CandidateProfile,
    limit: int = 8,
) -> list[dict[str, str]]:
    """
    Build a deterministic interview question plan.

    The plan is generated from the job requirements and candidate profile.
    Keeping this function deterministic is important because LangGraph
    may replay a node after an interrupt.
    """
    questions: list[dict[str, str]] = []

    must_have_skills = [
        requirement.label or requirement.raw
        for requirement in job.requirements
        if requirement.importance == "must"
    ]

    other_skills = [
        requirement.label or requirement.raw
        for requirement in job.requirements
        if requirement.importance != "must"
    ]

    candidate_projects = [
        experience.title
        for experience in profile.experiences
        if experience.title
    ]

    # Technical questions: prioritize must-have skills.
    for skill in must_have_skills[:3]:
        questions.append({
            "kind": "technical",
            "question": (
                f"How would you apply {skill} to solve a practical "
                "problem related to this role?"
            ),
        })

    # Fill missing technical slots from other job requirements.
    for skill in other_skills:
        if len([q for q in questions if q["kind"] == "technical"]) >= 3:
            break

        questions.append({
            "kind": "technical",
            "question": (
                f"What is your understanding of {skill}, and how "
                "would you use it in this position?"
            ),
        })

    # Behavioral questions grounded in the candidate's profile.
    if candidate_projects:
        project = candidate_projects[0]
        questions.append({
            "kind": "behavioral",
            "question": (
                f"Tell me about a challenge you faced while working "
                f"on {project}, and how you handled it."
            ),
        })
    else:
        questions.append({
            "kind": "behavioral",
            "question": (
                "Tell me about a challenging task you completed and "
                "how you approached it."
            ),
        })

    questions.append({
        "kind": "behavioral",
        "question": (
            "Describe a time you had to learn a new technical skill "
            "to complete a task. How did you approach it?"
        ),
    })

    # Role-specific questions.
    questions.append({
        "kind": "role",
        "question": (
            f"What do you think are the most important challenges "
            f"for someone working as a {job.title or 'professional in this role'}?"
        ),
    })

    questions.append({
        "kind": "role",
        "question": (
            "How would you prioritize your work during your first "
            "30 days in this position?"
        ),
    })

    return questions[:limit]