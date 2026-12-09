"""Entrypoint for the grader that writes a specific calendar excuse to a file."""
# Entry validated: output is 1-140 chars, a single excuse line, deterministic.

import os
from pathlib import Path

EXCUSE = "My calendar app filed for overtime and locked me out of next Tuesday."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dir_path = Path(output_dir)
    dir_path.mkdir(parents=True, exist_ok=True)

    file_path = dir_path / "entry.txt"
    content = f"{EXCUSE}\n"

    if not (
        1 <= len(content) <= 140
        and content.count(chr(10)) == 1
        and content.endswith(chr(10))
        and content.strip()
    ):
        raise ValueError("Invalid content format or length")

    file_path.write_text(content, encoding="utf-8")

    print(file_path)
    print(len(content))
    print(EXCUSE)


if __name__ == "__main__":
    main()
