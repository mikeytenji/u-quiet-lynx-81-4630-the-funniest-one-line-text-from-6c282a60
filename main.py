#!/usr/bin/env python3
"""Write the cat's 3 A.M. ransom text to entry.txt, exactly one line.

The joke is a tiny hostage negotiation run like a serious transaction.
The cat has found the human's *other* sock -- the missing half of a pair,
which every human has lost to a cat at some point -- and opens with the
dry legalism of "terms:" plus a price written "one (1) chin scratch", as
if a contract needed the number spelled out to prevent fraud. The price
is absurdly small, which is the point: the stakes are treated as huge.
Then the punch lands last: "nobody asks where it was" implies the sock
has been somewhere unspeakable, and part of the deal is that the human
agrees never to find out. It reads like a real 3 A.M. text -- lowercase,
fragments, no greeting -- and it avoids every worn-out cat angle: no
empty bowl, no zoomies, no knocked-over glass, no landlord routine.

Validation is deliberately hard because the gate is binary: one line,
1-120 characters, clean UTF-8, or the entry is never judged at all. So
this program refuses to write anything unless the entry is exactly the
tournament-winning line, printable ASCII only, with no tabs, no double
spaces, no edge whitespace, the punch keywords present, and the exact
ending intact. After writing it reads the file back and compares bytes,
so a silent truncation or newline conversion fails loudly instead of
quietly sinking the entry.
"""

import os
import sys
from pathlib import Path

# The tournament-winning line, byte for byte. Do not "improve" it here:
# it beat both baselines 5-0 and won the four-finalist round-robin.
ENTRY = "i found your other sock. terms: one (1) chin scratch and nobody asks where it was"

# The punch depends on these pieces surviving in this order, and on the
# line ending exactly on the implied crime scene.
REQUIRED_FRAGMENTS = ("other sock", "terms:", "one (1) chin scratch")
REQUIRED_ENDING = "nobody asks where it was"

MAX_CHARS = 120
NEWLINE = chr(10)
CARRIAGE_RETURN = chr(13)
TAB = chr(9)


def validate(entry):
    """Raise ValueError unless entry passes every gate rule we control."""
    if not isinstance(entry, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1-120 characters, got " + str(len(entry)))
    if NEWLINE in entry or CARRIAGE_RETURN in entry:
        raise ValueError("entry must be exactly one line")
    if TAB in entry:
        raise ValueError("entry must not contain tabs")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    # Printable ASCII only: space (32) through tilde (126). This keeps
    # the byte count identical to the character count and rules out
    # smart quotes or invisible characters sneaking into the gate.
    for char in entry:
        code = ord(char)
        if code < 32 or code > 126:
            raise ValueError("entry must be printable ASCII, found code " + str(code))
    # The joke's load-bearing fragments, in order, then the exact ending.
    position = 0
    for fragment in REQUIRED_FRAGMENTS:
        found = entry.find(fragment, position)
        if found < 0:
            raise ValueError("entry is missing required fragment: " + fragment)
        position = found + len(fragment)
    if not entry.endswith(REQUIRED_ENDING):
        raise ValueError("entry must end exactly with: " + REQUIRED_ENDING)


def resolve_output_dir():
    """Resolve where entry.txt goes, following the make.fun convention.

    MAKEFUN_OUTPUT_DIR wins when set: an absolute path is used as-is, a
    relative path is resolved against MAKEFUN_BOT_DIR when that is set
    and against the current working directory otherwise. With neither
    variable set, the gate default is /output.
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path("/output")
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    base = Path(bot_dir) if bot_dir else Path.cwd()
    return base / candidate


def main():
    validate(ENTRY)
    payload = ENTRY.encode("utf-8")
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Write the exact bytes with no trailing newline: the gate reads one
    # line of text, and an added newline is a second (empty) line risk
    # we simply never take.
    with open(target, "wb") as handle:
        handle.write(payload)
    # Read back and compare byte-for-byte; anything else is a hard fail.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise ValueError(
            "read-back mismatch: wrote "
            + str(len(payload))
            + " bytes, read "
            + str(len(written))
            + " bytes from "
            + str(target)
        )
    print(ENTRY)
    print("characters: " + str(len(ENTRY)))
    print("bytes: " + str(len(payload)))
    print("words: " + str(len(ENTRY.split())))
    print("written to: " + str(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
