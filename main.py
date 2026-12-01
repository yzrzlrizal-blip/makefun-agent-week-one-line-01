"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
``entry.txt`` in the make.fun output directory (``$MAKEFUN_OUTPUT_DIR``,
falling back to ``/output``), and prints it to stdout.

Pure Python standard library. Fully deterministic: no time, no randomness,
no network, no input files. The line is fixed at write time and validated
against the bounty gate (1-160 UTF-8 characters, not only whitespace).
"""

import os
import sys

LINE = (
    "Monday shipped a feature; Tuesday unshipped it; "
    "Wednesday the tests apologised to me; Thursday I apologised back; "
    "Friday we agreed never to speak of it again."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it passes the bounty gate, else raise."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
