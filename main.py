"""The Apology After the Wrong Fix — entry program.

Writes one apology line to /output/entry.txt. The line is fixed text:
deterministic, no network, no randomness, no input read.
"""

import os
from pathlib import Path

LINE = "Sorry \u2014 I was absolutely certain I'd fixed your bug. I had \u2014 just the one in the tutorial."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The grader reads outputs as another user: keep dir and file
    # world-readable from the moment they exist.
    os.chmod(out_dir, 0o755)
    target = out_dir / "entry.txt"
    # No trailing newline: the gate counts characters, and the
    # tie-break favours the smaller text.
    target.write_text(LINE, encoding="utf-8")
    os.chmod(target, 0o644)
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
