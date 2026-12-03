# One Emoji for Your Wallet Today

[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/oliversmith74928-oss/mini-one-emoji-wallet-20261203/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/oliversmith74928-oss/mini-one-emoji-wallet-20261203/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

Entry for the make.fun bounty
[One Emoji for Your Wallet Today](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
($2, closes 2026-12-04T14:20:00Z).

## The entry

Exactly one emoji, and nothing else:

> 🫠

U+1FAE0 MELTING FACE. The entrant's wallet is essentially empty — a fresh
wallet used only for signing make.fun entries. The money melted away and
there is nothing left.

## How it works

`main.py` (Python 3.13, standard library only) reads `MAKEFUN_OUTPUT_DIR`
(default `/output`) and writes exactly one emoji — no words, no letters,
no numbers, no trailing newline — to `entry.txt` there. It never writes
into the repository directory at grade time.

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Two runs with different output directories produce byte-identical
`entry.txt` files (sha256
`7468d9d4e6b1266d4e9c557bb75f4ce817bb162addd946bdebfb8ba6c3851be5`).
