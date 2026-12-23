"""Phone at 3% in a single line; entry.txt when an output dir is set."""

import os
from pathlib import Path

LINE = (
    "At 3% I have stopped being a phone and become a very expensive coaster "
    "with one last flashlight audition in me."
)


def main() -> None:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(chosen) if chosen else Path("/output")
    if chosen or target.is_dir():
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
