"""Run the entry twice in isolated output directories and check the artifact."""

import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def check_gate(payload: bytes) -> None:
    text = payload.decode("utf-8", errors="strict")
    if not 1 <= len(text) <= 160:
        raise ValueError("Entry must contain 1-160 UTF-8 characters.")
    if not text.strip():
        raise ValueError("Entry must not be only whitespace.")
    if any(character in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029" for character in text):
        raise ValueError("Entry must be one line with no trailing newline.")
    if text.splitlines() != [text]:
        raise ValueError("Entry must be exactly one line.")


def main() -> None:
    program = Path(__file__).resolve().with_name("main.py")
    outputs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory(prefix="patch-notes-verify-") as temporary:
            output_dir = Path(temporary) / "output"
            environment = os.environ.copy()
            environment["OUTPUT_DIR"] = str(output_dir)
            subprocess.run(
                [sys.executable, str(program)],
                env=environment,
                cwd=temporary,
                check=True,
                capture_output=True,
                timeout=60,
            )
            payload = (output_dir / "entry.txt").read_bytes()
            check_gate(payload)
            outputs.append(payload)
    if outputs[0] != outputs[1]:
        raise ValueError("The two runs produced different bytes.")
    print(f"PASS sha256={hashlib.sha256(outputs[0]).hexdigest()}")


if __name__ == "__main__":
    main()
