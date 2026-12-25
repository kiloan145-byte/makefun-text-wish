"""One Sentence: The Text Message You Wish You Had Sent.

Final rebuild: 731 nights of paying to hear a father's voicemail
promise he'd call back, ended by a stranger asking who the sender
was looking for — and the sender answering nobody.
Writes one sentence (1 to 240 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only, deterministic, no network or model calls.
"""

import os

LINE = (
    "dad, i kept paying $15 a month for 731 nights to hear your "
    "voicemail promise you'd call back, but tonight a stranger "
    "answered, asked who i was looking for, and i said nobody"
)


def validate_entry(text):
    """Enforce the bounty gate: one sentence, 1-240 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")


def main() -> None:
    validate_entry(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
