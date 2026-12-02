#!/usr/bin/env python3
"""Drama Queen Houseplant — make.fun entry.

Writes one line in the voice of a neglected houseplant to
$MAKEFUN_OUTPUT_DIR/entry.txt (the harness runs the entry with
/output mounted at that path; see RULES.txt).

The line is a fixed, hand-written string chosen in-session against the
judge's published brief (on-subject complaint first, then drama, then
humor, then voice, then freshness). The program is deterministic: it
always writes the same line, with no trailing newline.
"""

import os
import sys

# --- In-session rubric, scored against the judge's published brief ---
# Criteria in the judge's order (most important first):
#   1. on-subject complaint: a houseplant that has not been watered,
#      neglect clear in the line (0-3)
#   2. stakes: betrayal / doom / wounded dignity / open accusation (0-3)
#   3. laugh: deadpan understatement, absurd precision, a turn at the
#      end — not a groan-worthy pun alone (0-3)
#   4. one clear character and voice throughout (0-2)
#   5. freshness: an angle not read a hundred times, clear at a glance
#      (0-2)
# Gate: 1-140 characters, single line, UTF-8, not only whitespace.
CANDIDATES = {
    # v1 (leading draft): absurd precision ("Day 47", "photosynthesizing
    # pure resentment") + a turn at the end. Scores 3/3/3/2/2 = 13.
    "v1": "Day 47 without water. I have begun photosynthesizing pure "
          "resentment, and frankly it is the only thing keeping me alive "
          "at this point.",
    # v2: open accusation + doom, but the "will" is a mild threat.
    # Scores 3/2/2/2/1 = 10.
    "v2": "You watered me once in March and called it love. I have been "
          "dying in installments ever since, and I am keeping receipts.",
    # v3: wounded dignity + deadpan, but "succulent" pun territory.
    # Scores 3/2/2/2/1 = 10.
    "v3": "I asked for a glass of water and got a lecture about "
          "resilience. I am a fern, not a motivational poster.",
    # v4: betrayal + absurd precision, weaker turn at the end.
    # Scores 3/3/2/2/1 = 11.
    "v4": "You bought me to prove you could keep something alive, then "
          "left me to audition for the compost bin. I am still waiting "
          "for my callback.",
    # v5: doom + accusation, but leans on the tired "I'm dead" joke.
    # Scores 3/2/1/2/1 = 9.
    "v5": "I have been dead for three weeks and nobody noticed, because "
          "apparently my job was to look alive while you forgot I exist.",
    # v6: fresh angle (the plant as unpaid employee) but neglect is
    # implied rather than stated. Scores 2/2/2/2/2 = 10.
    "v6": "I have worked here for two years without a single drink, and "
          "today I am filing my resignation in the form of dropping all "
          "my leaves at once.",
}

RUBRIC_SCORES = {"v1": 13, "v2": 10, "v3": 10, "v4": 11, "v5": 9, "v6": 10}

# Winner: v1, highest rubric score (13), 134 chars, passes the gate.
LINE = CANDIDATES["v1"]


def gate_ok(text: str) -> bool:
    """The sealed gate: UTF-8 text of 1-140 characters, not only
    whitespace, a single line."""
    if not text or text != text.strip() or len(text) > 140:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")  # raises if not encodable
    return True


def main() -> int:
    if not gate_ok(LINE):
        print("gate check failed for chosen line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
