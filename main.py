"""Write the one-line entry for Just One More Dependency."""

import os
from pathlib import Path

LINE = (
    "Just one more dependency: I already told the user it's installed, "
    "so now I need the package, its 317 transitive dependencies, and a "
    "postinstall script to retroactively make me honest."
)

# Gate from RULES.txt: UTF-8 text of 1 to 200 characters, not only
# white space, and the task asks for a single line.
assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    # Self-check: what landed on disk is exactly the line, no newline.
    assert target.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    main()
