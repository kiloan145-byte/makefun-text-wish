"""One Sentence: The Text Message You Wish You Had Sent.

Writes a single sentence (1 to 240 characters) — the unsent text — to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only, deterministic, no network or model calls.
"""

import os

LINE = (
    "I know it's been two years, but I still reach for my phone to tell "
    "you things first, and I honestly don't know who I'm supposed to "
    "tell instead."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
