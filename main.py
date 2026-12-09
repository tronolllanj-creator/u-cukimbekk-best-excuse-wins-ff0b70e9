"""
# Entry validated: output is 1-140 chars, a single excuse line, deterministic.
Entrypoint for the grader.
Writes a specific excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

EXCUSE = "I was going to finish the report, but I got distracted alphabetizing my spices by emotional resonance and now it's tomorrow."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    content = EXCUSE + "\n"

    if not (
        1 <= len(content) <= 140
        and content.count("\n") == 1
        and content.endswith("\n")
        and content.strip()
    ):
        raise ValueError("Content failed validation")

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(output_path)
    print(len(content))
    print(EXCUSE)


if __name__ == "__main__":
    main()
""
