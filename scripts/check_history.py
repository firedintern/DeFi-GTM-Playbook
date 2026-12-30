#!/usr/bin/env python3
"""Pull the past values used to test older claims in the playbook, from DefiLlama's free API.

Usage: python3 scripts/check_history.py

Writes data/snapshots/2026-12-29-history-checks.csv. DefiLlama can revise its
history, so a later run may differ slightly. Standard library only.
"""
import csv
import datetime as dt
import json
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = pathlib.Path(__file__).resolve().parent.parent / "data/snapshots/2026-12-29-history-checks.csv"
END = "2026-12-29"
TVL = "https://api.llama.fi/protocol/{}"
COIN = "https://stablecoins.llama.fi/stablecoin/{}"
FEES = "https://api.llama.fi/summary/fees/{}?dataType={}"

# (used in, label, url, dates to read, also report the peak)
SERIES = [
    ("aave", "Aave TVL", TVL.format("aave"),
     ["2020-08-15", "2020-08-16", "2021-05-02", "2021-05-03", "2021-05-12", "2021-05-13", "2025-12-31"], False),
    ("aave", "Compound TVL", TVL.format("compound-finance"),
     ["2021-05-02", "2021-05-03", "2021-05-12", "2021-05-13"], False),
    ("uniswap", "Uniswap TVL", TVL.format("uniswap"),
     ["2020-01-01", "2020-09-05", "2020-09-09", "2020-09-10", "2020-09-16", "2020-09-20", "2021-01-01"], False),
    ("sky-maker", "DAI circulating", COIN.format(5),
     ["2023-08-01", "2023-09-01", "2025-01-01", "2025-03-31", "2025-06-30", "2025-08-27", END], False),
    ("sky-maker", "USDS circulating", COIN.format(209),
     ["2025-01-01", "2025-03-31", "2025-06-30", "2025-08-27", END], True),
    ("curve", "crvUSD circulating", COIN.format(110), [END], True),
    ("ethena", "USDe circulating", COIN.format(146), ["2024-03-13", "2024-03-14", "2024-04-01"], True),
    ("eigencloud", "EigenCloud TVL", TVL.format("eigencloud"), ["2023-06-14", "2023-06-15"], False),
    ("maple-finance", "Maple TVL", TVL.format("maple-finance"),
     ["2022-12-01", "2025-01-01", "2025-12-31"], False),
    ("pendle", "Pendle TVL", TVL.format("pendle"),
     ["2022-06-01", "2023-05-31", "2024-01-01", "2024-06-10", "2024-06-30", "2025-05-01", "2026-01-15",
      "2026-06-01", "2026-07-10"], True),
    ("spark", "Spark TVL", TVL.format("spark"), ["2025-06-17"], True),
    ("spark", "Spark Liquidity Layer TVL", TVL.format("spark-liquidity-layer"), [END], True),
]
# (used in, label, slug, data type, periods to sum by date prefix)
FLOWS = [
    ("sky-maker", "Sky revenue", "sky", "dailyRevenue", ["2022-10", "2023-12"]),
    ("spark", "Spark revenue", "spark", "dailyRevenue", ["2025"]),
    ("maple-finance", "Maple revenue", "maple-finance", "dailyRevenue", ["2024", "2025"]),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "defi-gtm-playbook-snapshot"})
    with urllib.request.urlopen(req, timeout=50) as res:
        return json.load(res)


def day(ts):
    return dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).date().isoformat()


def points(url):
    data = get(url)
    if "stablecoins" in url:
        rows = [(day(t["date"]), (t.get("circulating") or {}).get("peggedUSD")) for t in data["tokens"]]
    else:
        rows = [(day(p["date"]), p["totalLiquidityUSD"]) for p in data["tvl"]]
    return [(d, v) for d, v in rows if v and d <= END]


def series_rows(item):
    page, label, url, dates, want_peak = item
    pts = points(url)
    out = [(page, label, d, round(next(v for k, v in reversed(pts) if k <= d)), url) for d in dates]
    if want_peak:
        d, v = max(pts, key=lambda p: p[1])
        out.append((page, label + " (peak)", d, round(v), url))
    return out


def flow_rows(item):
    page, label, slug, kind, periods = item
    url = FEES.format(slug, kind)
    chart = [(day(t), v) for t, v in get(url)["totalDataChart"]]
    return [(page, label + " (sum)", p, round(sum(v for d, v in chart if d.startswith(p))), url) for p in periods]


def main():
    with ThreadPoolExecutor(6) as pool:
        groups = list(pool.map(series_rows, SERIES)) + list(pool.map(flow_rows, FLOWS))
    with OUT.open("w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["case_study", "measure", "date_or_period", "value_usd", "source_url"])
        w.writerows(row for g in groups for row in g)
    print(OUT.read_text())


if __name__ == "__main__":
    main()
