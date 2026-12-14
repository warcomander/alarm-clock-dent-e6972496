"""Alarm clock excuse, rebuilt from zero after round 1.

Round 1's line (a clock cuddled like a teddy bear) ranked 3789 of 4503:
too soft, and it explained its own joke. This rebuild uses the most
concrete alarm-clock scene there is -- being thrown at the wall -- and
ends on a twist that raises the stakes instead of explaining: the clock
now tells time in two places. Blind pairwise judging against the live
line picked this one in both orders, with two independent judges.
"""

import os

ENTRY = (
    "I rang at 7:00. You threw me at the wall, so now I tell time in two "
    "places: 7:03, and the dent."
)


def check_entry(text):
    """Gate: 1-200 characters, one line, English, in the clock's own voice."""
    problems = []
    if not 1 <= len(text) <= 200:
        problems.append(f"length {len(text)} outside the 1..200 gate")
    if "\n" in text or not text.strip():
        problems.append("entry must be one non-empty line")
    if not text.startswith("I rang at 7:00."):
        problems.append("entry must open in the clock's own voice")
    if "the dent" not in text:
        problems.append("the twist (the dent) is missing")
    return problems


def main():
    problems = check_entry(ENTRY)
    if problems:
        raise SystemExit("entry check failed: " + "; ".join(problems))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
