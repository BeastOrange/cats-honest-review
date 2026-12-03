"""Entry generator for the make.fun cat review bounty."""

import os
from pathlib import Path
import tempfile

ENTRY = (
    "Food's on time, the laptop bed's warm, but he locks doors at night "
    "and files my 3 a.m. zoomies under 'noise complaint.'"
)


def write_atomic(target: Path, data: bytes) -> None:
    """Write data to target via a temporary file in the target directory."""
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=target.parent,
            prefix=".entry-",
            suffix=".tmp",
            delete=False,
        ) as handle:
            tmp_path = Path(handle.name)
            handle.write(data)
        os.replace(tmp_path, target)
    except OSError:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()
        raise


def validate_entry(entry: str) -> None:
    """Validate that entry is a non-blank single line within 1 to 120 characters."""
    if not entry.strip():
        raise ValueError("ENTRY must not be empty or whitespace-only")
    if "\n" in entry or "\r" in entry or len(entry.splitlines()) != 1:
        raise ValueError("ENTRY must be a single line without line breaks")
    if not (1 <= len(entry) <= 120):
        raise ValueError(f"ENTRY must be 1 to 120 characters, got {len(entry)}")


def main() -> None:
    """Validate ENTRY and write it as UTF-8 to /output/entry.txt with fallback."""
    validate_entry(ENTRY)
    data = ENTRY.encode("utf-8")
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            write_atomic(target, data)
            return
        except OSError:
            continue
    raise OSError("Failed to write entry.txt to /output/entry.txt or output/entry.txt")


if __name__ == "__main__":
    main()
