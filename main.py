"""Your Pillow Texts You at Midnight.

Writes one short funny line: the midnight message from the pillow itself.
The gate allows 1 to 140 characters and the brief wants a final period.
"""

import os
from pathlib import Path

# Revised draft: specific midnight grievances, then a deadpan verdict
# that only the thing you sleep on could deliver.
MESSAGE = (
    "You flipped me three times, cried once, and still blame me "
    "for the drool — we need couples therapy."
)

MAX_CHARS = 140


def check_message(text: str) -> None:
    """Fail loudly if the line breaks the gate or loses its period."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"message must be 1-{MAX_CHARS} characters")
    if "\n" in text:
        raise ValueError("message must be exactly one line")
    if not text.endswith("."):
        raise ValueError("message must finish with a period")


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    check_message(MESSAGE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    # Round-trip guard: the judge must read exactly this one line.
    if entry_path.read_text(encoding="utf-8").strip() != MESSAGE:
        raise RuntimeError("entry.txt does not match the intended message")


if __name__ == "__main__":
    main()
