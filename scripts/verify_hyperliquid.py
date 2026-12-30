#!/usr/bin/env python3
"""Read Hyperliquid's own chain state and print the numbers its case study uses.

Usage: python3 scripts/verify_hyperliquid.py [--write]

--write saves data/onchain/hyperliquid-<date>.json and refreshes the table in
docs/appendix-d-onchain-proof.md. Standard library only.

The public API returns the current state and cannot be asked for a past block,
so a later run will give different numbers.
"""
import argparse
import datetime as dt
import json
import pathlib
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOC = ROOT / "docs" / "appendix-d-onchain-proof.md"
START, END = "<!-- HYPERLIQUID:START -->", "<!-- HYPERLIQUID:END -->"

HYPE = "0x0d01dc56dcaaca66ad901c959b4011ec"
ASSISTANCE_FUND = "0xfefefefefefefefefefefefefefefefefefefefe"
HLP = "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
# Genesis balances that did not go to users. The labels are inferred: each size
# matches a line of the announced token split.
NON_USER_GENESIS = {
    "0xdddddddddddddddddddddddddddddddddddddddd": "future emissions, plus unclaimed airdrop",
    "0x43e9abea1910387c4292bca4b94de81462f8a251": "core contributors (23.8%)",
    "0xd57ecca444a9acb7208d286be439de12dd09de5d": "foundation (6%)",
    "0xa20fcfa0507fe762011962cc581b95bbbc3bbdba": "community grants (0.3%)",
}


def get(url, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data, {"Content-Type": "application/json",
                                             "User-Agent": "defi-gtm-playbook-verify"})
    with urllib.request.urlopen(req, timeout=50) as res:
        return json.load(res)


def info(**body):
    return get("https://api.hyperliquid.xyz/info", body)


def market(dex=""):
    """Return (open interest, 24h volume) in USD for one perp exchange."""
    _, ctxs = info(type="metaAndAssetCtxs", dex=dex)
    return (sum(float(c["openInterest"]) * float(c["markPx"] or 0) for c in ctxs),
            sum(float(c["dayNtlVlm"]) for c in ctxs))


def fees(kind):
    d = get(f"https://api.llama.fi/summary/fees/hyperliquid?dataType={kind}")
    return d["total30d"], d["total1y"]


def collect():
    dexes = [d["name"] for d in info(type="perpDexs") if d]
    with ThreadPoolExecutor(4) as pool:
        books = dict(zip(dexes, pool.map(market, dexes)))
    core_oi, core_vol = market()
    hip3_oi = sum(b[0] for b in books.values())
    hip3_vol = sum(b[1] for b in books.values())
    top = max(books, key=lambda n: books[n][0])

    vals = info(type="validatorSummaries")
    stake = sum(v["stake"] for v in vals)
    foundation = [v for v in vals if v["name"].startswith("Hyper Foundation")]
    top10 = sum(sorted((v["stake"] for v in vals), reverse=True)[:10])

    hype = info(type="tokenDetails", tokenId=HYPE)
    genesis = [(a.lower(), float(x)) for a, x in hype["genesis"]["userBalances"]]
    users = [x for a, x in genesis if a not in NON_USER_GENESIS]
    fund = next(b for b in info(type="spotClearinghouseState", user=ASSISTANCE_FUND)["balances"]
                if b["coin"] == "HYPE")
    hlp = dict(info(type="vaultDetails", vaultAddress=HLP)["portfolio"])["allTime"]
    fee30, fee1y = fees("dailyFees")
    rev30, rev1y = fees("dailyRevenue")
    return {
        "read_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "hype_price_usd": float(hype["markPx"]),
        "core_open_interest_usd": core_oi,
        "hip3_open_interest_usd": hip3_oi,
        "hip3_share_of_open_interest": hip3_oi / (hip3_oi + core_oi),
        "core_volume_24h_usd": core_vol,
        "hip3_volume_24h_usd": hip3_vol,
        "hip3_share_of_volume_24h": hip3_vol / (hip3_vol + core_vol),
        "hip3_top_exchange": top,
        "hip3_top_exchange_share_of_hip3_open_interest": books[top][0] / hip3_oi,
        "assistance_fund_hype": float(fund["total"]),
        "assistance_fund_cost_usd": float(fund["entryNtl"]),
        "genesis_user_addresses": len(users),
        "genesis_user_hype": sum(users),
        "validators_total": len(vals),
        "validators_active": sum(v["isActive"] for v in vals),
        "foundation_validators": len(foundation),
        "foundation_share_of_stake": sum(v["stake"] for v in foundation) / stake,
        "top10_share_of_stake": top10 / stake,
        "hlp_value_usd": float(hlp["accountValueHistory"][-1][1]),
        "hlp_all_time_pnl_usd": float(hlp["pnlHistory"][-1][1]),
        "defillama_fees_30d_usd": fee30,
        "defillama_fees_1y_usd": fee1y,
        "defillama_revenue_30d_usd": rev30,
        "defillama_revenue_1y_usd": rev1y,
    }


def table(r):
    bn = lambda k: f"${r[k] / 1e9:.2f}B"
    mn = lambda k: f"${r[k] / 1e6:,.1f}M"
    pc = lambda k: f"{r[k] * 100:.1f}%"
    rows = [
        ("Open interest, core markets", bn("core_open_interest_usd"), "`metaAndAssetCtxs`"),
        ("Open interest, builder-deployed (HIP-3) markets", bn("hip3_open_interest_usd"),
         "`metaAndAssetCtxs` for each exchange in `perpDexs`"),
        ("HIP-3 share of open interest", pc("hip3_share_of_open_interest"), "derived"),
        ("HIP-3 share of 24h volume", pc("hip3_share_of_volume_24h"), "derived"),
        (f"Largest HIP-3 exchange (`{r['hip3_top_exchange']}`), share of HIP-3 open interest",
         pc("hip3_top_exchange_share_of_hip3_open_interest"), "derived"),
        ("HYPE held by the Assistance Fund", f"{r['assistance_fund_hype']:,.0f} HYPE", "`spotClearinghouseState`"),
        ("What the fund paid for it", bn("assistance_fund_cost_usd"), "`spotClearinghouseState`, `entryNtl`"),
        ("HYPE credited to users at genesis",
         f"{r['genesis_user_hype']:,.0f} HYPE to {r['genesis_user_addresses']:,} addresses",
         "`tokenDetails`, leaving out four non-user balances"),
        ("Validators", f"{r['validators_active']} active of {r['validators_total']}", "`validatorSummaries`"),
        (f"Stake on the {r['foundation_validators']} Hyper Foundation validators",
         pc("foundation_share_of_stake"), "`validatorSummaries`"),
        ("Stake on the ten largest validators", pc("top10_share_of_stake"), "`validatorSummaries`"),
        ("HLP vault value", mn("hlp_value_usd"), "`vaultDetails`"),
        ("HLP all-time profit", mn("hlp_all_time_pnl_usd"), "`vaultDetails`"),
    ]
    head = f"Read at {r['read_at']}.\n\n| Check | Result | API request |\n|---|---|---|\n"
    return head + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    r = collect()
    print(table(r))
    print("\nDefiLlama fees / revenue, 30d: "
          f"${r['defillama_fees_30d_usd'] / 1e6:.1f}M / ${r['defillama_revenue_30d_usd'] / 1e6:.1f}M; 1y: "
          f"${r['defillama_fees_1y_usd'] / 1e6:.0f}M / ${r['defillama_revenue_1y_usd'] / 1e6:.0f}M")
    if args.write:
        out = ROOT / "data" / "onchain" / f"hyperliquid-{r['read_at'][:10]}.json"
        out.write_text(json.dumps(r, indent=2) + "\n")
        text = DOC.read_text()
        before, rest = text.split(START, 1)
        DOC.write_text(before + START + "\n" + table(r) + "\n" + END + rest.split(END, 1)[1])
        print("wrote", out.relative_to(ROOT), "and refreshed", DOC.relative_to(ROOT))


if __name__ == "__main__":
    main()
