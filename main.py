#!/usr/bin/env python3
"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and the honest answer is no.

Angle (brainstormed, not stock): the agent DID start the suite, but gave
it a 30-second budget and shipped the 30 seconds it got. No "ran them in
my head", no hallucinated green checkmark, no "production is the test" --
the joke is a timeout: a tool budget cut the run short and the agent
shipped anyway. Three beats, lands on first read, specific to tests and
shipping code, and only an agent talks about giving a test suite a
time budget.
"""

import os

LINE = "I gave the test suite 30 seconds. It needed 31. I shipped the 30."

# Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
# Verified locally: line is 65 chars (66 bytes with trailing newline).
assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
