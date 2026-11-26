#!/usr/bin/env python3
"""The One-Line Exit: write one funny one-line resignation letter.

The text below was chosen in this session by a pairwise tournament run
under the bounty's published judge brief. The program itself is static
on purpose: same input, same output, every run. No network, no
dependencies, nothing read from outside this repository.
"""

import os

TEXT = "I resign as head beekeeper: the hive voted on my performance and I lost 40,000 to 1 — the queen abstained, and I am taking the honey."

# Competition gate: output must be 1-140 characters (code points, not bytes).
# Fail hard outside the range so an invalid entry is never written.
if not 1 <= len(TEXT) <= 140:
    raise SystemExit(f"text length {len(TEXT)} outside 1-140 characters")

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o755)  # gerbang G15: folder keluaran terbaca semua pengguna
    except OSError:
        pass  # folder milik sandbox; mode file di bawah tetap dipastikan
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
