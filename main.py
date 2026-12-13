"""The Parrot Snoozed It — make.fun one-line excuse for being late.

Draft gate (batch-17 lessons):
- Counted repetition: the parrot snoozed the alarm six times.
- Named human who reacts: Sari is told he already left.
- Not the first idea: no traffic, no dead alarm clock, no dog —
  the neighbour's parrot impersonates the speaker instead.
- Turn: the final clause is the human consequence — Sari
  believes he left, so nobody wakes him.
- Deadpan, one line, no explanation after the turn.
"""

import os

ENTRY = (
    "Sorry I'm late: my neighbour's parrot learned my alarm, "
    "snoozed it six times in my voice, then told Sari I'd already left."
)


def validate_entry(entry, max_chars):
    """Check the bounty gate: one line, 1..max_chars characters."""
    if not 1 <= len(entry) <= max_chars:
        raise ValueError(f"entry length {len(entry)} outside 1..{max_chars}")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")


def main():
    validate_entry(ENTRY, 200)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
