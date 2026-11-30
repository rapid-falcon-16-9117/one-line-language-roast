"""One-Line Language Roast entry.

Writes a single-line roast of JavaScript (type coercion) to entry.txt
in the output directory.
"""

import os

ENTRY = 'JavaScript says `[] + []` is `""`, `[] + {}` is `"[object Object]"`, and my bank account is next.'


def main() -> None:
    # Gate self-check: one line, 1-160 characters, no trailing newline.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, must be 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
