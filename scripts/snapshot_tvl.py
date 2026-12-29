#!/usr/bin/env python3
"""Compare each protocol's DefiLlama TVL on two dates, using one method for both.

Usage: python3 scripts/snapshot_tvl.py --base 2026-07-10 [--end 2026-12-29]

Writes data/snapshots/<end>-tvl-history.csv. Uses DefiLlama's parent-protocol
history, which removes overlap between a protocol's products and excludes
borrowed funds. Standard library only.
"""
import argparse
import csv
import datetime as dt
import json
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
SLUGS = ["aave", "lido", "morpho", "sky", "spark", "eigencloud", "ethena", "maple-finance",
         "justlend", "ondo-finance", "ether.fi", "uniswap", "curve-finance", "pendle",
         "hyperliquid"]


def history(slug):
    req = urllib.request.Request(f"https://api.llama.fi/protocol/{slug}",
                                 headers={"User-Agent": "defi-gtm-playbook-snapshot"})
    with urllib.request.urlopen(req, timeout=50) as res:
        points = json.load(res).get("tvl") or []
    return [(dt.datetime.fromtimestamp(p["date"], dt.timezone.utc).date().isoformat(),
             p["totalLiquidityUSD"]) for p in points]


def on(points, day):
    return next((v for d, v in reversed(points) if d <= day), None)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True)
    ap.add_argument("--end", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
    args = ap.parse_args()
    with ThreadPoolExecutor(5) as pool:
        series = dict(zip(SLUGS, pool.map(history, SLUGS)))
    out = ROOT / "data" / "snapshots" / f"{args.end}-tvl-history.csv"
    with out.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["defillama_slug", f"tvl_{args.base}", f"tvl_{args.end}", "change_pct",
                    "peak_tvl", "peak_date", "below_peak_pct"])
        for slug, points in series.items():
            points = [p for p in points if p[0] <= args.end]
            a, b = on(points, args.base), on(points, args.end)
            if not a or not b:
                w.writerow([slug, "", "", "", "", "", ""])
                print(f"{slug:<15} no history")
                continue
            day, peak = max(points, key=lambda p: p[1])
            row = [slug, round(a), round(b), round((b / a - 1) * 100, 1),
                   round(peak), day, round((1 - b / peak) * 100, 1)]
            w.writerow(row)
            print(f"{slug:<15} {a/1e9:6.2f}B -> {b/1e9:6.2f}B {row[3]:+6.1f}%  peak {peak/1e9:.2f}B {day} (-{row[6]}%)")
    print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
