"""Write a validated, deterministic wallet confession as UTF-8 without a newline."""

import os
from pathlib import Path


ENTRY = (
    "You spent my last $42 on DoorDash to save $3 on delivery. "
    "Payday was yesterday. Today I'm just a leather frame for the receipt."
)


def validate_entry(entry: str) -> None:
    """Require 1–200 characters on one line, with no trailing line separator."""
    if not 1 <= len(entry) <= 200:
        raise ValueError("Entry must contain 1–200 characters.")
    if entry.splitlines() != [entry]:
        raise ValueError("Entry must be one line with no trailing newline.")


def write_entry() -> Path:
    """Validate and write ENTRY to MAKEFUN_OUTPUT_DIR (default /output)."""
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(ENTRY.encode("utf-8"))
    return output_path


if __name__ == "__main__":
    write_entry()
