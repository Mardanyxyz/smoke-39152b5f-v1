"""Smoke Detector Restaurant Review: one-line entry writer."""

import os
import stat

# Final line: beep-first detector voice, relatable "five more minutes",
# vivid meatball-meteorites image, oven-timer twist in the final clause.
LINE = (
    "BEEP BEEP BEEP — review: your 'five more minutes' turned the meatballs "
    "into meteorites and me into the world's least welcome oven timer."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
