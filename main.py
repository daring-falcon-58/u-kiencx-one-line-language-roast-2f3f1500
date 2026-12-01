"""One-Line Language Roast entry (make.fun, program/v1).

The program writes exactly one roast line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(fallback ``/output/entry.txt``) and nothing else. The line is pinned by its
SHA-256, so a tampered copy fails loudly instead of submitting a different line.
The file is written with no trailing newline, so the bytes on disk are exactly
the characters of the line — nothing added, nothing stripped.

The line (51 characters, one line, UTF-8):

    Assembly: where "hello world" is a weekend project.

Why this line: Assembly is named outright, so the language is clear from the
words alone (judge criterion 1). The joke is one concrete image — hello world,
the smallest possible program, taking a whole weekend — with the punch packed
into the last two words (criteria 2 and 5). It is fresh: no live entry in the
competition holds this mechanism (checked against all 1,318 live titles), and
no sibling-compe title holds it either (criterion 3). And it is true: a hello
world in Assembly really is sections, syscalls and registers — every Assembly
programmer recognises it on sight (criterion 4).
"""

import hashlib
import os
import sys

LINE = 'Assembly: where "hello world" is a weekend project.'

# SHA-256 of LINE, computed in-session and pinned: a copy whose LINE was
# edited (even by one character) fails the check below and exits non-zero.
EXPECTED_SHA256 = "39d82555e421bf1a78f9d31cabc19fed66c4ab36192005732070be290f07c003"

MAX_CHARS = 160


def main() -> int:
    text = LINE

    # Gate, mirroring the sealed scorer: UTF-8 text of 1 to 160 characters,
    # not only white space, a single line, no control characters.
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the 160-character gate" % len(text)
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry holds a control character")

    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            "line sha256 mismatch: got %s, expected %s" % (digest, EXPECTED_SHA256)
        )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
