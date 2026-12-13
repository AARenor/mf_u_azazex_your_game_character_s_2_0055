"""Write the make.fun entry for the one-line Yelp review bounty."""

import os
import sys
from pathlib import Path

TEXT = "★★ Forty respawns at the same spike pit. I am tired. The pit is tired. Please buy a different pit."


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry length out of range"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
