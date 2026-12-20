"""Even-Square Sum: exact sum of squares of the even integers on a line.

The grader drops one test line into ``/input/<id>.in`` (the only file
there) and reads the answer back from ``/output/<id>.out``.  The line
holds up to 500,000 space-separated integers of up to 1,000 digits
each, negatives and zero included, so the arithmetic must be exact
big-integer work -- floats and fixed-width ints both lose digits.

Speed notes: the whole input is read as bytes and split once.  Parity
is decided from the final digit byte, so odd integers (half the line,
including any 1,000-digit ones) never pay for an ``int()`` conversion
at all; only even tokens are converted and squared.
"""

import os
from pathlib import Path

# Byte values of the even decimal digits: 0, 2, 4, 6, 8.
EVEN_LAST_DIGITS = frozenset(b"02468")

INPUT_ENV_KEYS = ("MAKEFUN_INPUT_DIR", "INPUT_DIR")
OUTPUT_ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
FALLBACK_INPUT = Path("/input")
FALLBACK_OUTPUT = Path("/output")

UTF8_BOM = b"\xef\xbb\xbf"


def resolve_dir(env_keys, fallback):
    """First non-empty env var wins; otherwise the grader's default."""
    for key in env_keys:
        configured = os.getenv(key, "").strip()
        if configured:
            return Path(configured)
    return fallback


def even_square_sum(data):
    """Sum of squares of the even integers in whitespace-split bytes.

    Splitting on arbitrary whitespace (rather than single spaces)
    also absorbs a missing final newline, stray tabs, or blank lines
    without changing the result on a well-formed line.  Empty input
    has no even integers, so its sum is 0.
    """
    if data.startswith(UTF8_BOM):
        data = data[len(UTF8_BOM):]
    total = 0
    for token in data.split():
        if token[-1] in EVEN_LAST_DIGITS:
            value = int(token)
            total += value * value
    return total


def find_case_file(input_dir):
    """The single ``<id>.in`` file the grader placed in the input dir.

    Returns None when the directory is missing or holds no case file,
    so the caller can fall back to standard input for local runs.
    """
    try:
        names = sorted(os.listdir(input_dir))
    except OSError:
        return None
    cases = [name for name in names if name.endswith(".in")]
    if not cases:
        cases = [name for name in names
                 if (input_dir / name).is_file()]
    if not cases:
        return None
    return input_dir / cases[0]


def answer_name(case_file):
    """``f01.in`` is answered by ``f01.out``; stdin runs use entry.txt."""
    if case_file is None:
        return "entry.txt"
    return case_file.stem + ".out"


def run():
    input_dir = resolve_dir(INPUT_ENV_KEYS, FALLBACK_INPUT)
    output_dir = resolve_dir(OUTPUT_ENV_KEYS, FALLBACK_OUTPUT)
    case_file = find_case_file(input_dir)
    if case_file is not None:
        data = case_file.read_bytes()
    else:
        # No case file (a local smoke run): read stdin instead.  In
        # the grader stdin is closed, so this reads as empty -> 0
        # rather than hanging.
        import sys
        data = sys.stdin.buffer.read()
    answer = even_square_sum(data)
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / answer_name(case_file)
    destination.write_text(f"{answer}\n", encoding="ascii")


if __name__ == "__main__":
    run()
