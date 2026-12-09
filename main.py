"""ETH tomorrow price call — a make.fun entry.

Writes the single sharpest call on ETH for the next trading day to
/output/entry.txt: a committed direction, one named catalyst, and an
exact invalidation price. Grounded in the live ETH price of $1,430.76
(CoinGecko, 2026-12-09 ~00:07 UTC) and the Fed's December decision due
later today (a 25bp hike is ~95% priced in, with a hawkish dot plot).
"""

ENTRY = (
    "Short ETH tomorrow: the Fed's expected 25bp hike and hawkish dot plot "
    "will keep risk assets under pressure. "
    "Call dead if ETH trades above $1,480."
)
# Invalidation sits ~3.4% above the $1,430.76 reference price: a break
# of $1,480 would mean the hawkish-Fed pressure thesis has failed.

MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must be 1-240 chars"
    assert ENTRY.strip() == ENTRY, "entry must not have surrounding whitespace"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
