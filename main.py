#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- and nothing else -- to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output). No words, no letters, no numbers,
no trailing newline.

The entrant's wallet is essentially empty: a fresh wallet used only for
signing make.fun entries. The emoji is the melting face -- the money
melted away, and there is nothing left.
"""

import os

# U+1FAE0 MELTING FACE: the wallet melted away.
EMOJI = "\U0001fae0"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one emoji, exactly one write, no trailing newline: the
    # gate counts bytes, so nothing else may land in this file.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
