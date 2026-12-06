#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os
from pathlib import Path

ENTRY = "In 2027 the pawnshop queue wraps around the block, and the man at the front trades his wedding ring for a dozen eggs and a bus ticket home."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    assert len(text) == 139, f"entry length {len(text)} is not the expected 139"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    assert path.read_bytes() == text.encode("utf-8"), "written bytes differ from entry"
    assert len(path.read_text(encoding="utf-8")) == 139, "written entry length mismatch"
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
