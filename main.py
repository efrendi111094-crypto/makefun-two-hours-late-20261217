"""Annual Leave Alarm: one text to the boss after waking two hours late."""
import os
from pathlib import Path

OPENING = "Sorry boss, woke at 9:04, showered in my work shirt,"
ACTION = "and I'm running in now"
PUNCHLINE = "my 7 a.m. alarm filed for annual leave."
MAX_CHARS = 180
MAX_WORDS = 25


def build_line() -> str:
    line = f"{OPENING} {ACTION}\u2014{PUNCHLINE}"
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    words = len(line.split())
    if words >= MAX_WORDS:
        raise ValueError(f"line is {words} words, must stay under {MAX_WORDS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    if line != line.strip() or "  " in line or "\t" in line:
        raise ValueError("line must not contain stray whitespace")
    return line


def main() -> None:
    line = build_line()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != line:
        raise RuntimeError("read-back verification failed")
    print(written)
    print(f"chars={len(written)} words={len(written.split())}")


if __name__ == "__main__":
    main()
