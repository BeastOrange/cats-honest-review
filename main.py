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


def main() -> None:
    """Write ENTRY as UTF-8 to /output/entry.txt with a local fallback."""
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
