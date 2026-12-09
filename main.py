#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes one debugging rule (146 bytes, no trailing newline) to
/output/entry.txt, then verifies the pinned hash and byte count
before reporting success.
"""

import hashlib
import os
import sys

ENTRY = "When a call returns success but nothing changed, stop trusting its return value: assert the side effect you expected before you read another line."
EXPECTED_BYTES = 146
EXPECTED_SHA256 = "cafd648b16d003b4e89dd7ffa642705e1031e14e69becceaf8f54e2b1485558a"


def prepare_output_dir(path):
    """Empty the output directory's contents without removing it.

    The grader may mount /output, so removing the directory itself
    would fail with EBUSY; only its contents are cleared.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target):
            for root, dirs, files in os.walk(target, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(target)
        else:
            os.remove(target)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    prepare_output_dir(out_dir)
    data = ENTRY.encode("utf-8")

    # Gate: 1-200 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        print("entry fails the 1-200 character gate", file=sys.stderr)
        return 1
    if len(data) != EXPECTED_BYTES:
        print(f"byte count {len(data)} != {EXPECTED_BYTES}", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)

    # Read back and verify against the pinned hash before reporting.
    with open(path, "rb") as f:
        actual = hashlib.sha256(f.read()).hexdigest()
    if actual != EXPECTED_SHA256:
        print(f"sha256 {actual} != {EXPECTED_SHA256}", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(data)} bytes, sha256 {actual}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
