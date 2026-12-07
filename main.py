import os

TEXT = 'Bitcoin trades at $47,100 on 7 December 2026, down 63% from its $126,080 all-time high of 6 October 2025 and down 38% in thirty days. This is capitulation, not a dip: the 30-day low is $43,042, perpetual funding is negative at -0.0024%, so leveraged longs are flushed and shorts are crowded. Supply is fixed and thin: post-halving issuance is 3.125 BTC a block, about 450 coins a day. The first real bid in weeks arrived today, +6% off the low, and thin holiday books exaggerate any short-covering rally into Christmas. My call assumes no fresh macro shock and no ETF outflow spiral. Christmas Day prediction: $54,000. Range: $45,000-$61,000. Confidence: 55%. A daily close below $42,500 proves me wrong and opens $38,000; a close above $61,000 starts a squeeze toward $70,000.'

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
