import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "Grandma, I am a data analyst: I look at enormous piles of numbers until they confess what the company did wrong this month.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
