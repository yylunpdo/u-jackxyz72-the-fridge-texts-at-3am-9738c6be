#!/usr/bin/env python3
"""The Fridge Texts at 3AM entry.

Writes one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the text message a
fridge sends its owner at 3am.

The joke is the universal ritual, observed dryly by
the appliance itself. Everyone has done the 3am
fridge stare: open, look, close, open again, as if
new food might have spawned in the four seconds
between looks. The fridge reports the facts like a
slightly wounded witness -- nothing inside changed
-- and then lands the twist: the owner's standards
did. That is the whole late-night bargain in one
line: the same leftovers that were beneath notice
at dinner become a feast at 3am, and the fridge,
which watched it happen, is texting to say it
noticed.

Gate: UTF-8 text of 1 to 160 characters, not only
whitespace. Pure standard library, deterministic,
no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "3:07 a.m. You opened me, stared, closed me, then "
    "opened me again. Nothing in here changed. Your "
    "standards did."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is
    # what we wrote -- one fridge, one owner, one
    # second look four seconds later, and standards
    # quietly in freefall. The fridge noticed. It
    # always notices; tonight it finally texted.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
