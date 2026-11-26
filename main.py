"""Write the deterministic Real-Life Patch Notes entry (Python 3.13, stdlib only)."""

import os
from pathlib import Path


ENTRY = "v1.0.1: Fixed a bug where biting your cheek once enabled auto-renewal."
LINE_BREAKS = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("Entry must contain 1-160 characters.")
    if not ENTRY.strip():
        raise ValueError("Entry must not be only whitespace.")
    if any(character in LINE_BREAKS for character in ENTRY):
        raise ValueError("Entry must be exactly one line with no trailing newline.")
    payload = ENTRY.encode("utf-8", errors="strict")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
