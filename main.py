#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 plus one
sentence of reasoning to $MAKEFUN_OUTPUT_DIR/entry.txt.

Authorization: the user said "gas in semua misi yang mepet, lu bisa cek
sendiri" (21 Nov 2026) -- enter every tight-deadline mission at full speed.

Grounding (live, 6 Dec 2026 ~09:40 UTC): BTC ~$43,900-44,300 after a 26%
weekly crash to a $40,833 low (lowest since Jan 2024); RSI 15; US spot
Bitcoin ETFs bled a record $5.78-6.2B in November with a 10-day outflow
streak totalling $4.18B; a Fed rate hike is expected 9 December, one day
after the call's moment. The number sits mid-range: the oversold bounce
off the $40,833 low lifts price, but the outflow streak and the looming
hike cap the bounce before $45,500.

The text is a fixed string: no network, no randomness, no third-party
imports, so every run writes byte-identical output.
"""

import os
import sys

ENTRY_TEXT = (
    "$44,500 at 00:00 UTC on 8 December 2026: Bitcoin crashed 26% to a "
    "$40,833 low, RSI 15 shows the selling is spent, and $4.18B of ETF "
    "outflows plus the 9 December Fed hike cap the bounce."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    # MAKEFUN_OUTPUT_DIR may name a directory (the usual case) or a file.
    if out_dir.endswith(".txt"):
        out_path = out_dir
        directory = os.path.dirname(out_path) or "."
    else:
        directory = out_dir
        out_path = os.path.join(directory, "entry.txt")

    os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
