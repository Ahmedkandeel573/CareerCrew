# Interview Question Planner

Create a structured mock interview question plan using the provided job
analysis and candidate profile.

## Requirements

Generate between 6 and 8 questions:

- 3 technical questions based on the most important must-have skills.
- 2 behavioral questions grounded in the candidate's actual projects,
  experiences, or identified skill gaps.
- 1–2 role-specific questions based on the target job responsibilities.

## Question Quality

- Questions must be specific to the target role.
- Avoid generic questions when relevant candidate or job information exists.
- Avoid asking multiple questions in one question.
- Use clear, natural, professional language.
- Avoid repeating the same skill or topic unnecessarily.

## Grounding

- Use only the supplied job and candidate information.
- Do not invent candidate experience or qualifications.
- Use actual project or experience titles when available.
- If information is missing, ask a general question without assuming facts.

## Output Format

Return a JSON array. Each item must contain:

- kind: "technical", "behavioral", or "role"
- question: the interview question

Return valid JSON only. Do not include Markdown fences or explanations.