#!/usr/bin/env python3
"""Balanced brackets checker.

Reads the single .in file from MAKEFUN_INPUT_DIR (fallback /input),
checks each LF-terminated line for balanced (), [] and {} pairs
(all other bytes are ignored), and writes true/false per line to
MAKEFUN_OUTPUT_DIR (fallback /output) as <stem>.out.
"""

import os
import sys

# Translation table: map the six bracket bytes to small codes
# 0,1,2 for opening brackets and 3,4,5 for the matching closing
# brackets, so a closing code minus 3 equals its opening code.
_TABLE = bytearray(range(256))
_TABLE[40] = 0   # (
_TABLE[91] = 1   # [
_TABLE[123] = 2  # {
_TABLE[41] = 3   # )
_TABLE[93] = 4   # ]
_TABLE[125] = 5  # }
_TABLE = bytes(_TABLE)

# Every byte that is not a bracket is deleted during translation,
# which filters a line down to its brackets in one C-level pass.
_DELETE = bytes(
    byte for byte in range(256)
    if byte not in (40, 41, 91, 93, 123, 125)
)

_TRUE = b"true\n"
_FALSE = b"false\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    try:
        names = sorted(os.listdir(input_dir))
    except OSError:
        return 0
    candidates = [
        name for name in names
        if name.endswith(".in")
        and os.path.isfile(os.path.join(input_dir, name))
    ]
    if not candidates:
        return 0
    name = candidates[0]
    stem = name[:-3]

    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    # Split strictly on LF. A trailing LF produces a final empty
    # artifact element that is not a line; a file ending in two LFs
    # keeps one real empty line before that artifact. An empty
    # file has zero lines. Other Unicode line boundaries, VT, FF
    # and NUL stay inside the line and are ignored as non-brackets.
    if not data:
        lines = []
    else:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            lines.pop()

    out = []
    out_append = out.append
    stack = bytearray()
    stack_append = stack.append
    stack_pop = stack.pop
    table = _TABLE
    delete = _DELETE
    # Memoize short bracket sequences; repeated short lines are
    # common in many-lines inputs and a dict hit skips the scan.
    cache = {}
    cache_get = cache.get

    for line in lines:
        seq = line.translate(table, delete)
        size = len(seq)
        if size == 0:
            out_append(_TRUE)
            continue
        if size & 1:
            # An odd number of brackets can never balance.
            out_append(_FALSE)
            continue
        if size <= 64:
            cached = cache_get(seq)
            if cached is not None:
                out_append(_TRUE if cached else _FALSE)
                continue

        stack.clear()
        ok = True
        for code in seq:
            if code < 3:
                stack_append(code)
            elif stack and stack[-1] == code - 3:
                stack_pop()
            else:
                ok = False
                break
        if ok and stack:
            ok = False

        if size <= 64 and len(cache) < 16384:
            cache[seq] = ok
        out_append(_TRUE if ok else _FALSE)

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(b"".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
