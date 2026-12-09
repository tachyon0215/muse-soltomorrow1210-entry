#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "SOL Tomorrow: The Sharpest One-Line Call":
an exact SOL/USD call for tomorrow ($66 close) plus its single catalyst
(the $65 short-liquidation cluster, triggered by a close above $62.97).

Market context at build time (2026-12-09 ~15:16 UTC, public sources):
SOL traded near $62.7, up about 6.5% on the day after bouncing off a
$58.58 low; recent closes were $59.70 (Dec 8), $59.15 (Dec 7) and
$61.20 (Dec 6), and the token is down about 26% over one month.
Published analysis identified $62.97 as the trigger level: a daily
close above it opens the $65 short-liquidation cluster.

Candidates compared against the judge's brief (complete call =
level + day + catalyst, concrete mechanism, conviction, clean read,
unique angle):
- A (selected): $66 close tomorrow via the $65 short-liquidation
  cluster - forced covering, not fresh buying, does the lifting.
  Names the trigger ($62.97), the cluster ($65) and the target ($66).
- B: $57 fade on a hawkish Fed hike - the Dec 9 hike is 95% priced,
  so it is the field's obvious catalyst, and the draft ran over the
  160-character gate.
- C: $68 relief squeeze if the Fed dot plot adds no 2027 hikes -
  depends on a dot-plot guess, a weaker and less concrete mechanism.

Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "SOL closes at $66 tomorrow, as today's close above $62.97 triggers the $65 short-liquidation cluster and forced covering, not fresh buying, does the lifting."
TEXT = LINE + "\n"

def validate(text: str) -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    # The call must stay complete: exact level ($66), day (tomorrow)
    # and the single catalyst (the $65 short-liquidation cluster).
    body = text.rstrip("\n")
    if not (1 <= len(body) <= 160):
        raise ValueError("entry length out of gate")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    for token in ("$66", "tomorrow", "$62.97", "$65", "short-liquidation"):
        if token not in body:
            raise ValueError(f"entry lost a required element: {token}")

def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
