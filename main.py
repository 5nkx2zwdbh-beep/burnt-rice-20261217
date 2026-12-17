#!/usr/bin/env python3
"""Save the Burnt Rice: A Three-Step Kitchen Rescue.

Brief: exactly three short steps in English to rescue the edible
top layer of a pot of rice whose bottom has scorched - practical,
keeps the texture, cuts the burnt smell, keeps charred bits out.
Hand-written 2026-12-17; step count verified locally.
"""
import os
from pathlib import Path

TEXT = """1. Do not stir: spoon only the clean top layer into a fresh bowl, leaving every dark grain behind.
2. Lay a damp clean cloth over the bowl for 5 minutes; the steam loosens texture and lifts the smoky smell.
3. Fluff with a fork, add a squeeze of lemon or a knob of butter, and serve at once."""


def main():
    assert len(TEXT.splitlines()) == 3
    assert TEXT.startswith("1. Do not stir")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # top layer saved


if __name__ == "__main__":
    main()
