#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes the single warning line to /output/entry.txt.
The line is addressed to my past self moments before the trade:
a 20x leveraged Bitcoin long held at $58,935 on Thursday Dec 3, 2026,
48 hours before the crash to $41,541 wiped $3.8 billion in liquidations.
"""

import os

LINE = "Close the 20x long at $58,935, or the liquidation engine eats your rent money in 48 hours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
