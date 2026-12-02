"""
demo_session.py: run the real graph with the real Interview Coach (owner: Member 6).

    python -m agents.interview.demo_session                 # auto answers
    python -m agents.interview.demo_session --interactive   # you type the answers
"""

import argparse

from agents.interview import agent as interview
from graph.builder import build_graph
from graph.session import answer_question, get_session_state, start_session
from tools.document_parser import load_cv, load_job

SUPERVISOR_ANSWERS = {
    "unclear_cv": {"confirmed": True},
    "low_fit": {"continue": True},
    "approve": {"approved": True},
    "fix_input": {"stop": True},
    "not_a_job": {"stop": True},
}
AUTO_TEXT = "I built a small project with this, cleaned the data, tested it, and improved the result."


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--cv", default="data/samples/synthetic_cv_01.pdf")
    parser.add_argument("--job", default="data/samples/job_01.txt")
    args = parser.parse_args()

    calls = {"n": 0}
    original = interview.structured_call

    def counted(*a, **k):
        calls["n"] += 1
        return original(*a, **k)

    interview.structured_call = counted

    from config import load_yaml

    modes = {**load_yaml("agents.yaml"), "interview": "real"}
    graph = build_graph(scenario="happy", modes=modes)

    sid = "demo-interview"
    question = start_session(graph, sid, load_cv(args.cv), load_job(args.job))

    while question is not None:
        kind = question["kind"]
        print(f"\n[{kind}] {question['text']}")
        if kind in ("interview_answer", "interview_follow_up"):
            text = AUTO_TEXT
            if args.interactive:
                text = ""
                while not text.strip():
                    text = input("your answer (one line)> ")
            answer = {"stop": True} if text.strip().lower() == "stop" else {"answer": text}
        else:
            answer = SUPERVISOR_ANSWERS[kind]
        question = answer_question(graph, sid, answer)

    state = get_session_state(graph, sid)
    print("\nTimeline:")
    for i, line in enumerate(state["events"], 1):
        print(f"  {i:>2}. [{line['agent']:<10}] {line['message']}")

    print("\nInterview result:")
    for i, t in enumerate(state.get("interview") or [], 1):
        s = t.score
        scores = (s.relevance, s.depth, s.structure, s.evidence) if s else None
        print(f"  Q{i} ({t.kind}) scores={scores} follow_up={'yes' if t.follow_up else 'no'}")
    print(f"\nLLM calls in the interview agent: {calls['n']}")
    print(f"stopped: {state.get('stopped', False)}")


if __name__ == "__main__":
    main()