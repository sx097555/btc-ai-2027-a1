#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (one line, at most 180 characters).

The call: by the end of 2027, Bitcoin overtakes stablecoins as the
settlement currency of the AI-agent economy on x402. It is checkable
against public x402 facilitator payment data: either over half of
agent-to-agent payments settle in BTC by 31 December 2027, or they do not.
"""

import os

ENTRY = (
    "By 31 December 2027, over 50% of AI-agent-to-agent payments on x402 "
    "will settle in Bitcoin, not stablecoins \u2014 BTC becomes the agent "
    "economy's default money."
)

# Judging anchors from the brief: the line must name Bitcoin, AI and 2027.
REQUIRED_ANCHORS = ("Bitcoin", "AI", "2027")


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
    for anchor in REQUIRED_ANCHORS:
        assert anchor in ENTRY, f"entry is missing required anchor: {anchor}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
