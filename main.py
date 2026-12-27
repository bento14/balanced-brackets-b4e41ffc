"""Balanced brackets checker.

Reads the single ``<id>.in`` file from the input directory and writes
``<id>.out`` to the output directory: one lowercase ``true`` or
``false`` per input line, each followed by an LF.

A line is balanced when every bracket it opens is closed by the
matching kind later on the same line, in reverse order of opening.
Only the six ASCII bracket bytes ``( ) [ ] { }`` count; every other
byte is ignored, wherever it stands.  A line ends at an LF and
nowhere else, so the check works on raw bytes: no decoding, no
``splitlines`` (which would also split on vertical tab, form feed,
U+0085, U+2028 and friends), and no trimming (which would lose
empty first or last lines).  Working on bytes also makes the
answer independent of scripts, emoji, a byte-order mark and NUL
bytes in the input: none of their bytes is a bracket byte or an LF,
because UTF-8 continuation and lead bytes are all >= 0x80.

Method: one C-speed ``bytes.translate`` pass deletes every byte
except the six brackets and LF, shrinking text-heavy input before
any Python-level loop runs.  Each remaining line is then scanned
once with an explicit stack (a ``bytearray``), so nesting depth is
bounded only by memory, never by the recursion limit.  The scan
stops at the first mismatched closer.
"""

import os

# Bytes kept by the translate pass: LF and the six brackets.
_KEEP = frozenset((10, 40, 41, 91, 93, 123, 125))
_DELETE = bytes(b for b in range(256) if b not in _KEEP)

# For a closing bracket byte, the opening byte it must match.
# Openers map to 0, which no stack entry ever equals.
_MATCH = [0] * 256
_MATCH[41] = 40    # ) matches (
_MATCH[93] = 91    # ] matches [
_MATCH[125] = 123  # } matches {

_TRUE = b"true\n"
_FALSE = b"false\n"


def verdicts(data: bytes) -> bytes:
    """Return the exact output bytes for one input file's bytes."""
    if not data:
        return b""
    reduced = data.translate(None, _DELETE)
    lines = reduced.split(b"\n")
    if reduced.endswith(b"\n"):
        # The LF ending the last line does not start a further line.
        # An empty last line still survives: it is the empty segment
        # between the final two LFs.
        lines.pop()
    match = _MATCH
    out = []
    append = out.append
    stack = bytearray()
    for line in lines:
        if len(line) & 1:
            # An odd number of brackets can never pair up.
            append(_FALSE)
            continue
        stack.clear()
        ok = True
        for byte in line:
            opener = match[byte]
            if opener:
                if stack and stack[-1] == opener:
                    stack.pop()
                else:
                    ok = False
                    break
            else:
                stack.append(byte)
        append(_TRUE if ok and not stack else _FALSE)
    return b"".join(out)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(input_dir) if n.endswith(".in"))
    if not names:
        return
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(verdicts(data))


if __name__ == "__main__":
    main()
