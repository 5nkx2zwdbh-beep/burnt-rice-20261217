#!/usr/bin/env python3
"""Exactly three steps to rescue scorched rice. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = '1. Do not stir: spoon only the clean top layer into a fresh bowl, leaving every dark grain behind.\n2. Lay a damp clean cloth over the bowl for 5 minutes; the steam loosens texture and lifts the smoky smell.\n3. Fluff with a fork, add a squeeze of lemon or a knob of butter, and serve at once.'


def main():
    assert len(TEXT.splitlines()) == 3
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
