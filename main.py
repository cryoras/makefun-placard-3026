"""Write the selected museum wall-card sentence."""

import os
from pathlib import Path


ENTRY = (
    'The 2026 rice cooker used a button marked "Keep Warm" to preserve '
    "cooked rice at serving temperature while its owners waited for someone else "
    "to wash the pot."
)


def validate_entry(entry: str) -> None:
    """Reject anything that cannot pass the text gate."""
    if not isinstance(entry, str):
        raise TypeError("entry must be text")
    if not 1 <= len(entry) <= 280:
        raise ValueError("entry must be 1-280 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must not contain newlines")
    if not entry.endswith("."):
        raise ValueError("entry must end with one terminal period")
    if entry.count(".") != 1 or sum(entry.count(mark) for mark in ".?!") != 1:
        raise ValueError("entry must contain exactly one sentence")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
