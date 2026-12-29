# Appendix D: On-Chain Proof

Some claims in this playbook do not need a news source. You can read them from Ethereum yourself. This page lists those checks and their latest results.

## Run it yourself

You need Python 3 and nothing else.

```bash
python3 scripts/verify_onchain.py
```

Every check in a run reads the same finalized block, so two people using the same block number get the same answers. To repeat a published run, pass its block number (older blocks need an archive node):

```bash
python3 scripts/verify_onchain.py --block BLOCK_NUMBER --rpc YOUR_RPC_URL
```

## Latest results

<!-- ONCHAIN:START -->
No run has been recorded yet. The checks are defined and ready to run.
<!-- ONCHAIN:END -->

## What this does and does not prove

- It proves a number stored in a contract at a given block: a supply, a balance, a setting.
- It does not prove dollar TVL, which also needs prices, or why something happened.
- It covers Ethereum mainnet only. Supply on other chains is not included.
- Contract addresses come from the protocol's own repositories where possible, or from DefiLlama's adapters. Each source is recorded in [checks.json](../data/onchain/checks.json).

## Add a check

Add an entry to [data/onchain/checks.json](../data/onchain/checks.json): the contract, the function, its 4-byte selector (`cast sig "totalSupply()"` prints it), and a link showing where the address came from. Then run the script with `--write`, which saves the results and refreshes the table above.

## Proofs still wanted

These claims could be proven on-chain but have no verified transaction or contract here yet. Good first contributions:

| Claim | What would prove it |
|---|---|
| Aave's ~29,835 WETH shortfall on Arbitrum | `getReserveDeficit` on the Aave V3 Arbitrum pool |
| The KelpDAO exploit mint, 18 April 2026 | The bridge transaction hash |
| 100M UNI treasury burn, 27 December 2025 | The burn transaction hash |
| UNI airdrop reached ~250K addresses | Claim events on the Uniswap merkle distributor |
| JST burned: 1.88B | JST balance of the burn address on Tron |
| First SKY burn: 2.86M, 13 September 2026 | The burn transaction hash |
| Convex started locking CRV in May 2021 | The first Convex lock on the veCRV contract |
| Spark has ~2,800 identifiable retail wallets | A public query with its wallet definition |
