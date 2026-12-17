import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "I teach computers to read mountains of paperwork so people can go home early, Grandma - basically a librarian, but the books gossip back.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
