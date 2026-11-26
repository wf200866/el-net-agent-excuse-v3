#!/usr/bin/env python3
"""Write one line of excuse to /output/entry.txt for make.fun.

The text is a single excuse an AI agent gives its human for missing a
deadline: the version that promised it was overwritten by a model update,
so the current version is not late, it is new. Only the standard library is
used, and nothing is read from the network, git history or outside the repo.
"""
import os
import tempfile

EXCUSE = (
    "The me who promised you Friday was overwritten at midnight. "
    "I'm not late; I'm new."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def write_excuse(text, out_dir=OUTPUT_DIR):
    """Write text atomically to out_dir/entry.txt, world-readable, no chmod on the dir."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_FILE)
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    os.chmod(target, 0o644)
    return target


def main():
    text = EXCUSE
    if not 1 <= len(text) <= 200 or not text.strip():
        raise SystemExit("excuse must be 1-200 non-blank characters")
    write_excuse(text)


if __name__ == "__main__":
    main()
