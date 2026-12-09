"""The First $1,000 Playbook — make.fun entry.

Writes one short 7-day plan to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 900 characters, not only white space. This program checks the gate
itself before writing anything.
"""

import os
import sys

# The plan, kept as one chunk per day so the arithmetic stays visible.
PLAN_PARTS = [
    "Day 1: pick one job - missed-call text-back for dentists and plumbers.",
    "Your AI agent lists 100 local businesses from Google Maps, drafts each "
    "a short personal email, and you send 50. Start-up cost: $0 - a free "
    "agent, free email, free listings.",
    "Days 2-3: send the other 50 and follow up once. Expect about 5 replies "
    "and 3 demo calls.",
    "Day 4: on each call the agent builds a live demo in 20 minutes; charge "
    "$250 setup, paid by card before you install anything.",
    "Days 5-7: install for 4 clients - $250 x 4 = $1,000 in setup fees. The agent "
    "answers every missed call by text and books the appointment, so the "
    "owner sees new jobs the same day.",
    "Money lands by card the day each client signs, not at month-end. "
    "Only 3 sign? Add a $100 same-day rush fee.",
    "First step today: list 20 businesses that miss calls and send the "
    "first 10 emails.",
]

MAX_CHARS = 900


def build_plan() -> str:
    """Join the day chunks into the single entry text."""
    return " ".join(PLAN_PARTS)


def check_plan(plan: str) -> list[str]:
    """Return a list of gate failures; empty means the plan passes."""
    problems: list[str] = []
    if not plan.strip():
        problems.append("plan is empty or only white space")
    if len(plan) > MAX_CHARS:
        problems.append(
            f"plan is {len(plan)} characters, over the {MAX_CHARS} maximum"
        )
    if plan != plan.strip():
        problems.append("plan has leading or trailing white space")
    if "\n" in plan or "\r" in plan:
        problems.append("plan spans more than one line")
    return problems


def verify_output(path: str, expected: str) -> bool:
    """Read the file back and check its bytes match exactly."""
    with open(path, "rb") as f:
        return f.read() == (expected + "\n").encode("utf-8")


def main() -> int:
    plan = build_plan()
    problems = check_plan(plan)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(plan + "\n")

    if not verify_output(path, plan):
        print("gate failed: entry.txt read-back does not match", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(plan)} characters, gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
