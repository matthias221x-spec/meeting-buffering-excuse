"""Meeting excuse entry for make.fun.

Writes one line (the excuse given on waking from a doze in a meeting,
160 characters or fewer) to entry.txt in the output directory.
"""
import os
from pathlib import Path

LINE = (
    "Sorry, I wasn't asleep — I was buffering the Q3 roadmap, "
    "and my eyelids were just the loading screen."
)
MAX_CHARS = 160


def main() -> int:
    assert 1 <= len(LINE) <= MAX_CHARS
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
