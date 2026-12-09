#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes one debugging rule, 146 characters, to /output/entry.txt.

The rule names a real trap — a call that reports success while changing
nothing — and hands over a move a developer can apply the same day:
stop trusting the return value and assert the side effect instead.
"""

import hashlib
import os

RULE = (
    "When a call returns success but nothing changed, stop trusting its "
    "return value: assert the side effect you expected before you read "
    "another line."
)

EXPECTED_CHARS = 146
EXPECTED_BYTES = 146
EXPECTED_SHA256 = "cafd648b16d003b4e89dd7ffa642705e1031e14e69becceaf8f54e2b1485558a"


def main() -> None:
    text = RULE
    if not 1 <= len(text) <= 200:
        raise ValueError("rule must be 1 to 200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("rule must not be only whitespace")
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        raise ValueError("byte count changed: %d != %d" % (len(data), EXPECTED_BYTES))
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("rule text changed: sha256 mismatch")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
