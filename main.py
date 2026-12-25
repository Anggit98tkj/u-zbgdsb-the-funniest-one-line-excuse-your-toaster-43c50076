#!/usr/bin/env python3
"""Write one first-person toaster excuse to the entry output file."""

import os
import tempfile
from pathlib import Path

LINE = (
    "You haven't emptied my crumb tray since the sugar ants moved in, "
    "so I burned your toast black to smoke out the tenants you refuse to evict."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > 160:
        raise ValueError("entry exceeds 160 characters")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotation marks")
    return line


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
    except OSError:
        pass
    if preferred.is_dir() and os.access(preferred, os.W_OK | os.X_OK):
        return preferred / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = validate(LINE)
    target = output_path()
    fd, tmp_name = tempfile.mkstemp(dir=str(target.parent), prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, target)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
    written = target.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError("entry readback does not match")
    print(written)
    print(len(written))


if __name__ == "__main__":
    main()
