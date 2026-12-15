"""Writes one cheerful agent status line about a quick fix to /output/entry.txt."""

import os

LINE = (
    "Good news: the five-minute fix shipped! Three days, 41 files, and one renamed folder later, the button is finally the correct shade of blue."
)


def main() -> None:
    target_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
