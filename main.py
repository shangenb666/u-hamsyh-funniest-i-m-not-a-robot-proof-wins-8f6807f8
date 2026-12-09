"""Not-a-robot proof: three stacked human tells (a clicking knee,
failing bus captchas, Mum's 18:12 bin-bag text) fill the 25-word budget
exactly and end on a fresh, already-arrived household demand."""

import os
import sys
from pathlib import Path

ENTRY = (
    "I am human because my left knee clicks on stairs, I fail bus "
    "captchas, and Mum just texted at 18:12: bring bin bags home tonight."
)
MAX_CHARS = 250
MAX_WORDS = 25  # bounty cap: one sentence, at most 25 words and 250 chars


def validate(text: str) -> None:
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, cap is {MAX_WORDS}")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
