#!/usr/bin/env python3
"""Re-run the playbook's on-chain checks against any Ethereum JSON-RPC endpoint.

Usage:
    python3 scripts/verify_onchain.py                      # latest block, print only
    python3 scripts/verify_onchain.py --write              # also save results + table
    python3 scripts/verify_onchain.py --rpc URL --block N  # your node, a fixed block

Checks live in data/onchain/checks.json. Standard library only. Every call in a
run reads the same block, so anyone can repeat it and compare. Reading an old
block needs an archive node.
"""
import argparse
import datetime as dt
import json
import pathlib
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKS = ROOT / "data" / "onchain" / "checks.json"
DOC = ROOT / "docs" / "appendix-d-onchain-proof.md"
START, END = "<!-- ONCHAIN:START -->", "<!-- ONCHAIN:END -->"
DEFAULT_RPCS = ["https://ethereum-rpc.publicnode.com", "https://eth.llamarpc.com"]


def rpc(url, method, params):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(
        url, body, {"Content-Type": "application/json", "User-Agent": "defi-gtm-playbook-verify"})
    with urllib.request.urlopen(req, timeout=30) as res:
        out = json.load(res)
    if out.get("error"):
        raise RuntimeError(out["error"])
    return out["result"]


def pick_rpc(urls, chain_id):
    for url in urls:
        try:
            if int(rpc(url, "eth_chainId", []), 16) == chain_id:
                return url
            print(f"skip {url}: wrong chain", file=sys.stderr)
        except Exception as exc:
            print(f"skip {url}: {exc}", file=sys.stderr)
    sys.exit("No working RPC endpoint. Pass one with --rpc.")


def run_check(url, check, block):
    data = check["selector"] + "".join(a[2:].lower().rjust(64, "0") for a in check["args"])
    raw = rpc(url, "eth_call", [{"to": check["to"], "data": data}, block])
    if len(raw) < 66:
        raise RuntimeError("empty result (wrong address or function?)")
    if check["format"] == "address":
        return "0x" + raw[26:66]
    return int(raw[:66], 16) / 10 ** check["decimals"]


def show(row):
    if row.get("error"):
        return "failed: " + row["error"]
    if row["format"] == "address":
        return f"`{row['value']}`"
    if row["format"] == "ratio":
        return f"{row['value']:.1%}"
    return f"{row['value']:,.0f} {row['unit']}"


def table(result):
    lines = [f"Block [{result['block']}](https://etherscan.io/block/{result['block']}), "
             f"{result['block_time']}.", "",
             "| Check | Result | Contract | Used in |", "|---|---|---|---|"]
    for r in result["results"]:
        doc = f"[{pathlib.Path(r['doc']).stem}]({r['doc']})"
        contract = (f"[`{r['to'][:8]}…`](https://etherscan.io/address/{r['to']}) `{r['signature']}`"
                    if r.get("to") else "derived from the rows above")
        note = f" {r['note']}" if r.get("note") else ""
        lines.append(f"| {r['label']}.{note} | {show(r)} | {contract} | {doc} |")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rpc", action="append", help="JSON-RPC URL (repeatable)")
    ap.add_argument("--block", type=int, help="block number (default: latest finalized)")
    ap.add_argument("--write", action="store_true", help="save JSON and refresh Appendix D")
    args = ap.parse_args()

    spec = json.loads(CHECKS.read_text())
    url = pick_rpc(args.rpc or DEFAULT_RPCS, spec["chain_id"])
    head = rpc(url, "eth_getBlockByNumber", [hex(args.block) if args.block else "finalized", False])
    if not head:
        sys.exit("Block not found on this node.")
    block, stamp = head["number"], int(head["timestamp"], 16)

    rows, values = [], {}
    for check in spec["checks"]:
        row = dict(check)
        try:
            row["value"] = values[check["id"]] = run_check(url, check, block)
        except Exception as exc:
            row["error"] = str(exc)
        rows.append(row)
    for ratio in spec["ratios"]:
        row = dict(ratio, format="ratio")
        top, bottom = values.get(ratio["numerator"]), values.get(ratio["denominator"])
        if top is None or not bottom:
            row["error"] = "an input is missing"
        else:
            row["value"] = top / bottom
        rows.append(row)

    result = {
        "chain_id": spec["chain_id"],
        "block": int(block, 16),
        "block_time": dt.datetime.fromtimestamp(stamp, dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "results": rows,
    }
    print(f"block {result['block']} ({result['block_time']})")
    for r in rows:
        print(f"  {r['id']:<22} {show(r)}")

    if args.write:
        out = CHECKS.parent / f"results-{result['block_time'][:10]}.json"
        out.write_text(json.dumps(result, indent=2) + "\n")
        text = DOC.read_text()
        before, rest = text.split(START)
        DOC.write_text(before + START + "\n" + table(result) + "\n" + END + rest.split(END)[1])
        print(f"wrote {out.relative_to(ROOT)} and refreshed {DOC.relative_to(ROOT)}")
    sys.exit(1 if any(r.get("error") for r in rows) else 0)


if __name__ == "__main__":
    main()
