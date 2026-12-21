#!/usr/bin/env python3
"""Write the ai-stocks-vs-bitcoin-line entry text.

The kit grades this as ``python3 -P -s /bot/main.py`` in a sandbox with no
network, using only the Python standard library. The entry is one
deterministic line: no clock, randomness, network, or user input.

Output location:
  * ``$OUTPUT_DIR/entry.txt`` when OUTPUT_DIR is set and not blank;
  * otherwise ``/output/entry.txt``.

The output directory is created when missing. The text is validated against
the kit gate (UTF-8, 1-180 characters, not only whitespace) before writing,
then read back and re-validated after writing.
"""

import os
import sys
import tempfile
from pathlib import Path

ENTRY_TEXT = "Next 12 months go to AI stocks, not Bitcoin: compute and power are scarce enough to bill customers today, while a 21-million cap waits for a macro impulse."

MAX_CHARS = 180
MIN_CHARS = 1
DEFAULT_OUTPUT_DIR = "/output"


def validate_entry(text):
    """Mirror the sealed gate and enforce a clean single line.

    The gate is UTF-8 text of 1-180 characters that is not only white space.
    On top of that we require a single line, stripped edges, and no control
    characters so the entry cannot arrive with hidden layout noise.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS:
        raise ValueError("entry is empty")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains a control character")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not valid UTF-8 text") from exc


def resolve_output_path():
    """Return $OUTPUT_DIR/entry.txt if set, else /output/entry.txt.

    OUTPUT_DIR is read as data only. A blank/whitespace-only value falls back
    to the default directory; a non-blank value is used exactly as given.
    """
    raw = os.environ.get("OUTPUT_DIR", "")
    base = Path(raw) if raw.strip() else Path(DEFAULT_OUTPUT_DIR)
    return base / "entry.txt"


def write_entry(text, target):
    """Create the output directory and atomically write the exact text."""
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=".entry-", suffix=".tmp", dir=str(target.parent)
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def main():
    try:
        validate_entry(ENTRY_TEXT)
        target = resolve_output_path()
        write_entry(ENTRY_TEXT, target)
        written = target.read_text(encoding="utf-8")
        validate_entry(written)
        if written != ENTRY_TEXT:
            raise RuntimeError("written file does not match the entry text")
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(ENTRY_TEXT)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
