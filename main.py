"""One-line joke about AI agents, written for make.fun.

The grader runs this program with no network and an empty writable
/output directory; it must write one joke of 1-280 UTF-8 characters
to /output/entry.txt (see the kit's RULES.txt).

The joke is written atomically (temporary file in /output, then rename)
and read back to confirm exactly what was written, so a partial write
can never leave a truncated entry behind.
"""

import os

JOKE = (
    "My AI agent invented a citation, apologized for it, "
    "then invented a second citation to prove the first one was real."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text: str) -> str:
    """Return the joke ready to write, or fail loudly if it breaks the gate."""
    text = text.strip()
    if not text:
        raise SystemExit("joke is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def main() -> None:
    text = validate(JOKE)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    # Confirm the file on disk is exactly the joke we validated.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("written entry does not match the validated joke")


if __name__ == "__main__":
    main()
