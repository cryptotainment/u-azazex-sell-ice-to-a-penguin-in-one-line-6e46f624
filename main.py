"""Sell Ice to a Penguin in One Line (make.fun).

Writes a single pitch line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. Deterministic: the same line every run.
"""

import os
import sys

ENTRY = (
    "Your ice is free and everywhere, sir — which is exactly why you need "
    "mine: single-origin glacier ice, hand-chipped, aged ten thousand "
    "years, guaranteed never to melt on a penguin."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        print(f"entry length {len(text)} outside 1-199", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
