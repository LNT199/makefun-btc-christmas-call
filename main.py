import os

ENTRY = (
    "BTC $47,910 (Dec 7), +18% off Dec 5 low $40,833. AI-encryption (quantum) scare AI firms played down. "
    "Short-covering, not spot demand: $498M/24h liquidated, 60% shorts, funding -0.010%/8h. "
    "Spot ETFs bled record $6.2B in Nov, but 2026 outflows only $5.79B; Jan-Oct +$410M. "
    "IBIT $5.24B, 84% of Nov: concentration, not one seller. "
    "Exits -$423.5M (Nov 30) -> -$314.4M (Dec 1), 10th straight day. "
    "Halving Apr 2024: 450 BTC/day, 8,100 BTC ~$388M by Dec 25; Nov outflows ~287 days' supply. "
    "Dec 8-9 FOMC 96.6% +25 bps under Chair Warsh; Dec 10 CPI, 5.05% 10y yield decide. "
    "In-line hike clears Dec 5 event risk; relief runs part-way, capped by outflows if CPI tame, exits fade. "
    "Wrong <$40,833 on +50 bps/hot CPI, >$56,000 on net inflows. "
    "Call: $50,500 Christmas Day 2026, $44,000-$56,000, 57% confidence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print("CHARACTERS:", len(ENTRY))


if __name__ == "__main__":
    main()
