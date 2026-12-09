#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Contest u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.
Writes one sentence, at most 25 words: proof the writer is a real human,
not an AI. Funny first, believable second.

Candidates (one sentence each):
1. I typed my password wrong three times, blamed the keyboard, and still clicked 'remember me'. (15 words)
2. I failed the captcha twice, then picked every traffic light out of pure spite. (14 words)
3. I once argued with a toaster about whose turn it was to make breakfast — and lost. (17 words)
4. I have 47 unread emails, three chargers for a phone I no longer own, and strong opinions about airplane food. (21 words)
5. I cried at a dog food commercial, then ate cereal straight from the box, standing over the sink. (18 words)

PICK: #1 — the most universally human self-own: wrong password, blame
the tool, then trust the tool with the password anyway. 15 words.

Revision (round 2): "and still clicked" became "then clicked ... anyway" —
the sequence reads more naturally and "anyway" is the punch word. 15 words.
"""

import os

ENTRY = "I typed my password wrong three times, blamed the keyboard, then clicked 'remember me' anyway."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
