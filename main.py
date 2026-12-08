#!/usr/bin/env python3
"""Write one growth sentence for AgentQuest to /output/entry.txt.

Stdlib only. The sentence names a concrete, buildable change to the
badge/check-in loop: a streak-gated badge that only mints after sustained
daily check-ins, so every check-in day moves the entrant toward a mint.
One sentence, one idea, one mechanism: streak -> mint -> profile showcase.
"""

import os

SENTENCE = (
    "Mint a 'Streak Keeper' badge only after 7 straight daily check-ins, "
    "reset the streak on a missed day, and mint a gold version at 30 days "
    "that sits at the top of the profile."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
