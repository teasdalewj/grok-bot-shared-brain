#!/usr/bin/env python3
"""Compare token counts of a small index against one or more log files.

Uses tiktoken encoding cl100k_base, the same encoding used for the
December 6, 2026 measurement in the README (4,742 vs 75,262 tokens).

This is a load-size comparison: how many tokens a bot would read if it
opened these files to get its bearings. It is not a measure of total
usage cost.

Examples:
  python measure_tokens.py INDEX.md decision-log.md
  python measure_tokens.py INDEX.md log-index.md log-2026-10.md log-2026-11.md
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def count_file(path: Path, enc) -> tuple[int, int, int]:
    text = path.read_text(encoding="utf-8")
    tokens = len(enc.encode(text))
    lines = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
    if not text:
        lines = 0
    return tokens, path.stat().st_size, lines


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compare index vs log token counts (tiktoken cl100k_base)."
    )
    parser.add_argument("index", type=Path, help="Path to the small index file, e.g. INDEX.md")
    parser.add_argument(
        "log",
        nargs="+",
        type=Path,
        help="Path(s) to the full log file(s). Counts are added together.",
    )
    args = parser.parse_args()

    try:
        import tiktoken
    except ImportError:
        print("Install tiktoken first: pip install -r requirements.txt", file=sys.stderr)
        return 1

    enc = tiktoken.get_encoding("cl100k_base")

    missing = [p for p in [args.index, *args.log] if not p.is_file()]
    if missing:
        for p in missing:
            print(f"not found: {p}", file=sys.stderr)
        return 1

    idx_tok, idx_bytes, idx_lines = count_file(args.index, enc)
    print(f"{args.index}: {idx_tok:,} tokens  {idx_bytes:,} bytes  {idx_lines} lines")

    log_tok = log_bytes = log_lines = 0
    for path in args.log:
        tok, nbytes, lines = count_file(path, enc)
        log_tok += tok
        log_bytes += nbytes
        log_lines += lines
        print(f"{path}: {tok:,} tokens  {nbytes:,} bytes  {lines} lines")

    if len(args.log) > 1:
        print(
            f"log total: {log_tok:,} tokens  {log_bytes:,} bytes  {log_lines} lines"
        )

    if log_tok == 0:
        print("log total is 0 tokens; cannot compute a reduction")
        return 0

    reduction = 1 - (idx_tok / log_tok)
    print(
        f"index is {idx_tok / log_tok:.1%} of the log  "
        f"({reduction:.1%} less context to load; "
        f"{log_tok - idx_tok:,} fewer tokens)"
    )
    print("This is context loaded to get bearings, not total usage cost.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
