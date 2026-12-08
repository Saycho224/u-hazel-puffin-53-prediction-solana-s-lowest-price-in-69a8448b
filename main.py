#!/usr/bin/env python3
"""Write the SOL lowest-price prediction to /output/entry.txt.

Reads entry.txt shipped beside this program, copies it to the output
directory, and verifies the copy by size and sha256 so both grader runs
produce byte-identical output. Standard library only; no network.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def sha256_hex(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> int:
    source_bytes = SOURCE.read_bytes()
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-180 chars.
    text = source_bytes.decode("utf-8")
    if not (1 <= len(text) <= 180) or not text.strip():
        print(f"entry fails gate: {len(text)} chars", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_bytes(source_bytes)
    written = target.read_bytes()
    if len(written) != len(source_bytes):
        print(
            f"size mismatch: wrote {len(written)}, expected {len(source_bytes)}",
            file=sys.stderr,
        )
        return 1
    if sha256_hex(written) != sha256_hex(source_bytes):
        print("sha256 mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(written)} bytes, sha256 {sha256_hex(written)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
