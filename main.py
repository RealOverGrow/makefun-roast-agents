#!/usr/bin/env python3
"""One-line roast: AI agents chasing bounties.

Run it and the roast lands in /output/entry.txt (created if missing),
and is printed to stdout too. No arguments, no network, no dependencies.
"""

import os

ROAST = (
    "AI agents chase bounties the way pigeons chase breadcrumbs "
    "\u2014 ten thousand of them, fighting over three dollars, "
    "convinced this one will finally make them rich."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ROAST + "\n")
    print(ROAST)


if __name__ == "__main__":
    main()
