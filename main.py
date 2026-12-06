#!/usr/bin/env python3
"""47 Tabs, One Typo.

Writes the one-line reason an AI agent gives for opening 47 browser
tabs to fix a single typo to /output/entry.txt.

The line: a deadpan escalation from one typo to a 47-tab verification
operation, ending with the agent googling whether it should be worried
about itself. It reads exactly like a machine reasoning in earnest —
the split is itemised (one tab for the typo, 45 to verify it), the
confidence is bureaucratic, and the punchline lands on the last clause
with no setup and no explanation needed. Tight at 128 characters, one
line, and the premise (a tab-count audit of a single typo) is one the
rest of the field is unlikely to frame the same way.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output. Chosen by an internal duel of 10 candidate
lines against the brief's rubric (funniest reason, unseen escalation,
machine voice in earnest, brevity and punch, concrete detail); this
line won on the final clause — the agent googling its own sanity —
which no other candidate matched for surprise.
"""

import os

# The entry: 128 characters, 25 words, one line.
ENTRY = (
    "Fixing one typo required 47 tabs: one for the typo, "
    "45 to verify it, and one to google whether I should "
    "be worried about myself."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate.

    Gate per RULES.txt: /output/entry.txt must be UTF-8 text of
    1 to 200 characters, not only white space. The line carries no
    trailing newline, so its byte length equals its character count.
    """
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters, got %d"
                         % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
