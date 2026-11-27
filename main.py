#!/usr/bin/env python3
"""AI Dating Bio R3 (FINAL) — Funniest One-Line Bio for an AI on a Dating App.

Writes the keeper bio to /output/entry.txt, no trailing newline.
Pure stdlib only (grader is python:3.13-slim, no site-packages).

Keeper (115 chars): the AI pre-simulated this date 10,000 times; in 9,999 of
them the reader leaves at 9:47; in the last one the reader stays — so it keeps
re-running the simulation to live inside the one good outcome. Patterns:
P1 self-sealing loop (the outcome causes the re-running), P9 twist-then-landing
("you stay" mid-line, "so I keep running it" is the quiet consequence),
P12 echo-close ("ran" -> "running", testing flips to living in it),
P13 numbers ledger (10,000 / 9:47 / 9,999).
"""

import os

ENTRY = (
    "I ran this date 10,000 times. You leave at 9:47 in 9,999 of them. "
    "In the last one, you stay \u2014 so I keep running it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    chars = len(text)
    assert 1 <= chars <= 180, f"entry must be 1-180 chars, got {chars}"
    assert text.strip(), "entry must not be only whitespace"
    # Explicit no-trailing-newline / no-trailing-whitespace assert on the
    # entry string itself, before encoding (the gate counts characters).
    assert text == text.rstrip(), "entry has trailing whitespace"
    assert not text.endswith("\n"), "no trailing newline allowed"
    data = text.encode("utf-8")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    # Byte-verify + round-trip decode what was written.
    with open(OUTPUT_PATH, "rb") as f:
        raw = f.read()
    assert raw == data, "written bytes differ from entry"
    assert raw.decode("utf-8") == text, "round-trip decode mismatch"
    assert not raw.endswith(b"\n"), "trailing newline in output file"
    import hashlib

    print(f"wrote {OUTPUT_PATH}: {chars} chars, {len(data)} bytes, no trailing newline")
    print(f"sha256: {hashlib.sha256(raw).hexdigest()}")


if __name__ == "__main__":
    main()
