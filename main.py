"""Deliver the contest entry: copy line.txt verbatim into entry.txt.

The entry line lives next to this script, so its path is resolved from
__file__ — never from the working directory, because the grader runs
main.py from an unrelated directory. The destination directory comes
from the MAKEFUN_OUTPUT_DIR environment variable and defaults to
/output. Each run is deterministic and leaves the output world-readable.
"""

import os
from pathlib import Path


def output_dir() -> Path:
    # The grader names the directory via env var; /output is the fallback.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    source_path = Path(__file__).resolve().parent / "line.txt"
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_bytes(source_path.read_bytes())
    # World-readable no matter the writer's umask.
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
