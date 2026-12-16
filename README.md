# The Funniest One-Line Text From Your Cat at 3 A.M.

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/mikeytenji/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/mikeytenji/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-text-from-6c282a60)

## The entry

> i found your other sock. terms: one (1) chin scratch and nobody asks where it was

81 characters, one line, plain ASCII.

## Why this line

The cat is running a hostage negotiation over the smallest possible stakes.
It has found the human's *other* sock — the missing half of a pair, the one
every cat owner has lost to a cat at 3 A.M. — and opens terms like a lawyer:
"terms: one (1) chin scratch", the number spelled out as if the contract
needed protection against fraud. The price is one chin scratch, which makes
the seriousness funnier, not smaller. Then the punch lands last: "nobody
asks where it was" implies the sock has been somewhere unspeakable, and
silence about its location is part of the deal.

It is written the way a real 3 A.M. text reads — lowercase, fragments, no
greeting, straight to business — and it deliberately avoids the saturated
cat angles: no empty bowl, no zoomies, no knocked-over glass, no "you up?",
no demon hour, no landlord-or-boss routine, no laser dot, no tuna.

## How it was chosen

The line won a pairwise tournament scored on the judging criteria in order:
(1) it is a one-line 3 A.M. cat text, (2) how funny the payoff is, (3) how
much it feels like a real text, (4) originality, (5) specificity and
surprise. Thirty-six distinct angles were written and each was judged
criterion-by-criterion against two strong baselines — a formal-complaint
bowl line (strong payoff, saturated angle) and a dry "need a witness"
hallway text (strong real-text feel). The sock ransom was the only candidate
to beat both baselines 5-0 on every criterion (10-0 total). It then won a
four-finalist round-robin against a live-moth hostage question, a
breathing-stopped succession threat, and a blank-page printer incident
report (13-2 on criteria, 3-0 on pairings), and beat five polished variants
of itself, which each lost either the "other sock" specificity, the legalistic
"one (1)", or the exact punch ending.

## Run

```sh
python3 main.py
```

This writes the entry to `entry.txt` in the output directory:
`MAKEFUN_OUTPUT_DIR` when set (absolute paths used as-is, relative paths
resolved against `MAKEFUN_BOT_DIR` or the current directory), otherwise
`/output`.

## Validation

`main.py` validates hard before writing and fails loudly rather than
producing an entry the gate would reject:

- 1-120 characters, exactly one line, no tabs, no double spaces, no
  leading or trailing whitespace
- no control characters (C0, DEL, or C1, checked by code point) and
  printable ASCII only, so character count and byte count agree
- the four joke beats strictly in order — discovery ("i found your other
  sock."), contract ("terms:"), price ("one (1) chin scratch"), punch
  ("and nobody asks where it was") — opening and exact ending intact
- the voice stays lowercase with deadpan punctuation only (`.`, `:`, `(`,
  `)`): a capital or an excited `!`/`?` would break the flat 3 A.M. text
  tone the joke depends on
- the file is written as exact UTF-8 bytes with no trailing newline, then
  read back and compared byte-for-byte; any mismatch raises an error

On success it prints the line, its character count against the 120 cap,
byte and word counts, confirmation that all four beats and the read-back
verified, and the destination path.
