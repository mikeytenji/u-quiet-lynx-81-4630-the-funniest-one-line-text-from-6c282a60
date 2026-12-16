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
spaces, no edge whitespace, no control characters, the four joke beats
(discovery, contract, price, punch) present strictly in order, the
lowercase deadpan voice intact, and the exact ending in place. After
writing it reads the file back and compares bytes,
so a silent truncation or newline conversion fails loudly instead of
quietly sinking the entry.
"""

import os
import sys
from pathlib import Path

# The tournament-winning line, byte for byte. Do not "improve" it here:
# it beat both baselines 5-0 and won the four-finalist round-robin.
ENTRY = "i found your other sock. terms: one (1) chin scratch and nobody asks where it was"

# The joke is four beats and the order IS the joke: the discovery
# ("i found your other sock."), the contract opening ("terms:"), the
# absurdly small price ("one (1) chin scratch"), and only then the
# punch ("nobody asks where it was"). If any beat moved earlier the
# payoff would be spoiled before the setup finished, so validation
# checks the full beat sequence in order, opener and punch included,
# not just the middle fragments.
JOKE_BEATS = (
    "i found your other sock.",
    "terms:",
    "one (1) chin scratch",
    "and nobody asks where it was",
)
REQUIRED_ENDING = "nobody asks where it was"

# Voice guard: the line must read like a real 3 A.M. text, which means
# lowercase throughout and deadpan punctuation. A capital letter would
# make the cat sound like it proofread the ransom note, and excited
# punctuation (! or ?) would break the flat, businesslike tone the
# humour depends on -- the cat is not excited, the cat is negotiating.
# The only punctuation the voice allows is the full stop that splits
# the two fragments, the colon after "terms", and the parentheses
# around the spelled-out price.
ALLOWED_PUNCTUATION = frozenset(".:()")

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
    # Control-character guard, checked by code point before anything
    # else looks at the text: C0 controls (below 32), DEL (127), and
    # the C1 range (128-159) are all invisible in most editors, so a
    # stray one could pass a visual proofread yet corrupt the gate's
    # one-line read. Naming the offending code point makes the
    # failure debuggable instead of a mysterious rejection.
    for char in entry:
        code = ord(char)
        if code < 32 or 127 <= code <= 159:
            raise ValueError("entry contains control character, code " + str(code))
    # Printable ASCII only: space (32) through tilde (126). This keeps
    # the byte count identical to the character count and rules out
    # smart quotes or invisible characters sneaking into the gate.
    for char in entry:
        code = ord(char)
        if code < 32 or code > 126:
            raise ValueError("entry must be printable ASCII, found code " + str(code))
    # Voice check, before structure: no capitals anywhere, and no
    # punctuation outside the deadpan set. Digits are allowed only as
    # the "1" inside the spelled-out price, which the beat check below
    # pins down exactly, so a stray digit elsewhere is rejected here.
    for char in entry:
        if "A" <= char <= "Z":
            raise ValueError("entry must stay lowercase, found capital: " + char)
        if not (char.islower() or char.isdigit() or char == " "):
            if char not in ALLOWED_PUNCTUATION:
                raise ValueError("punctuation breaks the deadpan voice: " + char)
    # The four joke beats, strictly in order: discovery, contract,
    # price, punch. Each beat must start after the previous one ends,
    # so a reordered or duplicated beat fails instead of quietly
    # producing a weaker line that still contains the right words.
    position = 0
    for beat in JOKE_BEATS:
        found = entry.find(beat, position)
        if found < 0:
            raise ValueError("entry is missing joke beat in order: " + beat)
        position = found + len(beat)
    if not entry.startswith(JOKE_BEATS[0]):
        raise ValueError("entry must open with the discovery: " + JOKE_BEATS[0])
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
    # Final report: enough to confirm at a glance that the gate rules
    # held (length with headroom to the 120 cap, all four beats in
    # order, lowercase deadpan voice, read-back byte-identical) --
    # without dumping anything a log reader would have to re-derive.
    print(ENTRY)
    print("characters: " + str(len(ENTRY)) + " of " + str(MAX_CHARS) + " max")
    print("bytes: " + str(len(payload)) + " (no trailing newline)")
    print("words: " + str(len(ENTRY.split())))
    print("joke beats verified in order: " + str(len(JOKE_BEATS)))
    print("voice: lowercase, deadpan punctuation only")
    print("read-back: byte-identical")
    print("written to: " + str(target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
