"""The Song on Repeat in Your Headphones the Longest - make.fun entry."""
import os
from pathlib import Path

LINE = "'Holocene' by Bon Iver - I replay 2:47, where the falsetto cracks on 'and at once I knew I was not magnificent,' on every winter train ride since 2019."
LIMIT = 200


def main():
    assert "\n" not in LINE, "entry must stay on one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
