#!/usr/bin/env python3
"""Entry program: one-line apology from a smart speaker that misheard its owner.

Writes exactly one line (109 characters) to the make.fun output directory.
Writes ONLY to MAKEFUN_OUTPUT_DIR/entry.txt; never writes into the repo.
"""

import os
import sys
import unicodedata

ENTRY = "Sorry \u2014 I heard 'play jazz' as 'pay tax,' so I filed ticket #4821 and ordered 47 pizzas to the wrong address."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 140):
        print(f"entry length {len(text)} outside 1..140", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    # Reject invisible formatting characters (Unicode category Cf) and
    # non-breaking space: the sealed scorer counts visible characters only,
    # so a hidden format char would silently change the entry's validity.
    bad = [c for c in text if unicodedata.category(c) == "Cf" or c == "\u00a0"]
    if bad:
        print(f"entry contains invisible characters: {[hex(ord(c)) for c in bad]}",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # Read-back verification: read only the file we just wrote.
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
