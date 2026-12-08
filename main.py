"""Daily Solana research formula: writes the workflow formula to
$MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-600 chars)."""

import os

FORMULA = (
    "07:00 UTC run: 1) CoinGecko SOL/USD + BTC dominance; 2) Helius RPC: "
    "24h active addresses, tx count, new-token mints; 3) Santiment: SOL "
    "social volume, funding rates (Binance/Drift). Score each 0-2 vs 30d "
    "median: price |chg|>5%, volume >2x median, funding |rate|>0.05%. ACT "
    "only if score>=4 AND two sources agree; else log and skip. Alert: "
    "Telegram high-priority if score>=5, digest 18:00 UTC otherwise. "
    "Dedup: Redis key signal+date, 24h TTL. Fail-safe: stale feed >15min "
    "-> reuse last good values, flag STALE, retry 3x/60s; quiet Sunday: "
    "thresholds x1.5. Cost cap: <200 RPC calls/day."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    assert 1 <= len(FORMULA) <= 600, f"formula length {len(FORMULA)} out of gate"
    assert FORMULA.strip(), "formula must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    # Verify the round-trip: what the grader reads must be exactly the formula.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == FORMULA, "entry.txt round-trip mismatch"
    assert 1 <= len(written.strip()) <= 600, "written entry out of gate"
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
