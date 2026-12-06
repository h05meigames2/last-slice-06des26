"""Last Slice, One Line - make.fun bounty entry.

Writes a single one-liner, in the voice of the last slice of pizza
left in the box that nobody took, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).

Python 3 stdlib only, no network, deterministic.
"""

import os
import sys

ENTRY_TEXT = (
    "I am the slice nobody took, which makes me, by every law of "
    "this kitchen, the property of whoever opens the box at midnight."
)

MAX_CHARS = 140


def validate(text):
    """Enforce the entry rules. Raises ValueError on any violation."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "\t" in text:
        raise ValueError("entry must not contain tabs")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "  " in text:
        raise ValueError("entry must not contain doubled spaces")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One voice, punch at the end: exactly one sentence, so the line
    # cannot trail off into a second thought (judge criterion 3).
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("entry must be exactly one sentence")
    # Spoken by the slice itself (judge criterion 1): the line must
    # name the slice, so it cannot be about any other topic.
    if "slice" not in text.lower():
        raise ValueError("entry must name the slice")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    text = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Re-read and verify byte-for-byte.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verification failed: entry.txt differs from ENTRY_TEXT")
    print("entry.txt: %d chars, %d bytes" % (len(text), len(data)))
    print("path: %s" % path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
