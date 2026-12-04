#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes one forecast text (at most 280 characters) to /output/entry.txt
(or $MAKEFUN_OUTPUT when set). Deterministic: no randomness, no network,
no input files. The text is fixed in this file.

The call: BTC $50,500 at 21:00 WIB on 5 December 2026. Grounded in the
market as of 4 December 2026 ~04:00 UTC: BTC ~$52,100, down ~12% in 24h
($58.6k high to $52.1k on ~$122B volume), hourly closes grinding lower
and the $53.7k bounce failed, with the overnight low of $51.3k close.
The drift toward the round $50k level puts BTC at $50,500 by the target
hour; reclaiming $53,700 would invalidate the call.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "BTC $50,500 at 21:00 WIB 5 Dec 2026. After a -12% day ($58.6k to "
    "$52.1k on $122B volume), hourly closes keep grinding lower, the "
    "$53.7k bounce failed and the $51.3k low is close, so the drift "
    "toward $50k puts BTC at $50,500. Wrong if BTC reclaims $53,700."
)


def _validate(text: str) -> bytes:
    """Enforce the competition gates and return the UTF-8 bytes to write.

    The entry must be 1-280 characters, not whitespace-only, and valid
    UTF-8. Raising here (before any write) keeps a bad entry from ever
    reaching the output file.
    """
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text.encode("utf-8")


def main() -> int:
    data = _validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    # Also leave a copy beside this script for local inspection. The
    # grader may run this in a read-only sandbox where the repo dir is
    # not writable, so this copy stays best-effort: a failure here must
    # never mask the successful write to the real output path above.
    try:
        Path(__file__).resolve().parent.joinpath("entry.txt").write_bytes(data)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
