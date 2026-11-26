import os
from pathlib import Path
import sys

out = Path(os.environ.get("OUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
entry = out / "entry.txt"
try:
    entry.write_bytes(b"137")
    text = entry.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 5 or not text.isdigit():
        raise ValueError("entry.txt must contain 1 to 5 digits")
except (OSError, UnicodeError, ValueError) as exc:
    print(f"entry validation/write failed: {exc}", file=sys.stderr)
    sys.exit(1)
