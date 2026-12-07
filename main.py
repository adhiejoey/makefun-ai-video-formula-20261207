"""Best AI Video Formula for Animation — make.fun entry generator.

Reads entry.txt (the formula, written next to this script), validates the
house gate (UTF-8, 1-1000 characters, not only whitespace), then writes it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and
verifies the copy is byte-identical before exiting 0.

Python standard library only. No network, no randomness, no arguments.
"""

import os
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_NAME = "entry.txt"
MAX_CHARS = 1000


def main() -> int:
    src = HERE / ENTRY_NAME
    raw = src.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        print(f"FAIL: {ENTRY_NAME} is not valid UTF-8: {exc}", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= MAX_CHARS:
        print(f"FAIL: {ENTRY_NAME} is {len(text)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    # Reject control characters (Unicode category Cc) other than tab,
    # newline and carriage return: a stray NUL/escape would corrupt the
    # formula text even though it still passes the length gate.
    bad = sorted({ch for ch in text
                  if unicodedata.category(ch) == "Cc"
                  and ch not in "\t\n\r"})
    if bad:
        print(f"FAIL: {ENTRY_NAME} contains control character(s): "
              + " ".join(f"U+{ord(c):04X}" for c in bad), file=sys.stderr)
        return 1
    if not text.strip():
        print(f"FAIL: {ENTRY_NAME} is only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / ENTRY_NAME
    dst.write_bytes(raw)

    copied = dst.read_bytes()
    if copied != raw:
        print("FAIL: output copy is not byte-identical to entry.txt",
              file=sys.stderr)
        return 1
    print(f"OK: wrote {len(text)} chars to {dst} (byte-identical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
